#!/usr/bin/env python3
"""Rekonstruktion der terminalmarkierten Einheitshülle aus einer endlichen DtN-Matrix.

Aufruf mit Python 3. Benötigt nur die Standardbibliothek. Der eigenständige
Rekonstruktionsschritt erhält ausschließlich die terminalindizierte Matrix,
die Liste ihrer verschiedenen Labels und einen Anker. Der Vergleich mit den
tatsächlichen Knoten und Pfaden erfolgt getrennt im Modelltest. Schurkomplement
und Inversion rechnen exakt mit Brüchen. Geprüft werden alle gelabelten
Bäume mit zwei bis fünf Knoten, jeder Anker und jede ihn enthaltende nichtleere
Terminalmenge. Die letzte Zeile gibt die Ergebnisse als JSON aus.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json


def require(condition, context):
    if not condition:
        raise AssertionError(context)


def unit_tree(code, size):
    """Dekodiere einen Prüfer-Code in gewichtete Kanten mit Leitwert eins."""
    counts = Counter(code)
    remaining = set(range(size))
    edges = []
    for vertex in code:
        leaf = min(v for v in remaining if counts[v] == 0)
        remaining.remove(leaf)
        edges.append((leaf, vertex, Fraction(1)))
        counts[vertex] -= 1
    u, v = sorted(remaining)
    return edges + [(u, v, Fraction(1))]


def inverse(matrix):
    """Invertiere eine reguläre quadratische Matrix über den rationalen Zahlen."""
    size = len(matrix)
    rows = [
        [Fraction(value) for value in row] + [Fraction(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for col in range(size):
        pivot = next((i for i in range(col, size) if rows[i][col]), None)
        if pivot is None:
            raise ValueError('Singuläre Matrix')
        rows[col], rows[pivot] = rows[pivot], rows[col]
        denominator = rows[col][col]
        rows[col] = [value / denominator for value in rows[col]]
        for i in range(size):
            if i == col or not rows[i][col]:
                continue
            factor = rows[i][col]
            rows[i] = [x - factor * y for x, y in zip(rows[i], rows[col])]
    return [row[size:] for row in rows]


def laplacian(size, edges):
    matrix = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for u, v, conductance in edges:
        matrix[u][u] += conductance
        matrix[v][v] += conductance
        matrix[u][v] -= conductance
        matrix[v][u] -= conductance
    return matrix


def terminal_matrix(matrix, terminals):
    """Eliminiere alle nicht zum Rand gehörigen Knoten eines verbundenen Netzes."""
    inside = [v for v in range(len(matrix)) if v not in terminals]
    inverse_inside = inverse([[matrix[u][v] for v in inside] for u in inside])
    return [
        [
            matrix[i][j] - sum(
                matrix[i][u] * inverse_inside[h][k] * matrix[v][j]
                for h, u in enumerate(inside) for k, v in enumerate(inside)
            )
            for j in terminals
        ]
        for i in terminals
    ]


def equivalent(kernel, address, other):
    t, k = address
    s, level = other
    return k == level and k <= kernel[t, s]


def adjacent(kernel, address, other):
    t, k = address
    s, level = other
    return abs(k - level) == 1 and min(k, level) <= kernel[t, s]


def reconstruct(terminals, response, anchor):
    """Verwende ausschließlich Randdaten, ohne Zugriff auf Kanten oder Innenknoten."""
    require(len(set(terminals)) == len(terminals) and anchor in terminals, 'Terminalindizes')
    keep = [i for i, v in enumerate(terminals) if v != anchor]
    kernel = {(u, v): Fraction(0) for u in terminals for v in terminals}
    if keep:
        reduced = [[response[i][j] for j in keep] for i in keep]
        inverse_reduced = inverse(reduced)
        for row, i in enumerate(keep):
            for col, j in enumerate(keep):
                kernel[terminals[i], terminals[j]] = inverse_reduced[row][col]
    for t in terminals:
        for s in terminals:
            value = kernel[t, s]
            require(value.denominator == 1 and 0 <= value <= min(kernel[t, t], kernel[s, s]),
                    ('Einheitsschritte', t, s, value))
    addresses = [(t, k) for t in terminals for k in range(int(kernel[t, t]) + 1)]
    representatives = []
    for address in addresses:
        if not any(equivalent(kernel, address, rep) for rep in representatives):
            representatives.append(address)
    edges = {
        (left, right) for left, right in combinations(representatives, 2)
        if adjacent(kernel, left, right)
    }
    return kernel, addresses, representatives, edges


def actual_paths(size, edges, anchor):
    neighbors = [[] for _ in range(size)]
    for u, v, _ in edges:
        neighbors[u].append(v)
        neighbors[v].append(u)
    paths = {anchor: [anchor]}
    stack = [anchor]
    while stack:
        v = stack.pop()
        for w in neighbors[v]:
            if w not in paths:
                paths[w] = paths[v] + [w]
                stack.append(w)
    return paths


def exhaustive():
    counts = Counter()
    for size in range(2, 6):
        vertices = list(range(size))
        for code in product(vertices, repeat=size - 2):
            tree = unit_tree(code, size)
            matrix = laplacian(size, tree)
            truth_edges = {frozenset((x, y)) for x, y, _ in tree}
            counts['labelled_trees'] += 1
            for anchor in vertices:
                paths = actual_paths(size, tree, anchor)
                others = [v for v in vertices if v != anchor]
                reference = inverse([[matrix[i][j] for j in others] for i in others])
                for number in range(size):
                    for sources in combinations(others, number):
                        terminals = (anchor, *sources)
                        response = terminal_matrix(matrix, terminals)
                        require(all(sum(row) == 0 for row in response), ('konstanter Modus', terminals))
                        kernel, addresses, reps, edges = reconstruct(terminals, response, anchor)
                        if number == 0:
                            require(reps == [(anchor, 0)] and not edges, 'Einpunktfall')
                            counts['pointed_singletons_separate'] += 1
                            continue
                        for t in sources:
                            for s in sources:
                                require(kernel[t, s] == reference[others.index(t)][others.index(s)],
                                        ('Vergleich mit voller geerdeter Inversion', code, terminals))
                        expected_vertices = set().union(*(set(paths[t]) for t in terminals))
                        actual_vertices = {paths[t][k] for t, k in reps}
                        require(actual_vertices == expected_vertices and len(reps) == len(expected_vertices),
                                ('Hüllenknoten', code, terminals))
                        for t, k in addresses:
                            for s, level in addresses:
                                require(equivalent(kernel, (t, k), (s, level)) == (paths[t][k] == paths[s][level]),
                                        ('Identifikation', code, terminals, (t, k), (s, level)))
                                counts['address_pairs'] += 1
                        for left, right in combinations(reps, 2):
                            t, k = left
                            s, level = right
                            real_edge = frozenset((paths[t][k], paths[s][level]))
                            require(((left, right) in edges) == (real_edge in truth_edges),
                                    ('Adjazenz', code, terminals, left, right))
                            counts['quotient_adjacencies_checked'] += 1
                        counts['pointed_terminal_sets_at_least_two'] += 1
    return dict(counts)


def counterexamples():
    path = [(0, 1, Fraction(1)), (1, 2, Fraction(1))]
    path_dtn = terminal_matrix(laplacian(3, path), [0, 2])
    weighted_edge = [(0, 1, Fraction(1, 2))]
    require(path_dtn == terminal_matrix(laplacian(2, weighted_edge), [0, 1]), 'Reihenersatz')
    pendant = path + [(1, 3, Fraction(1))]
    require(path_dtn == terminal_matrix(laplacian(4, pendant), [0, 2]), 'Unsichtbarer Außenast')
    # Eine Wiederholung des zweiten Labels dupliziert auch die entsprechende Zeile und Spalte.
    duplicate_minor = [[path_dtn[1][1]] * 2 for _ in range(2)]
    try:
        inverse(duplicate_minor)
    except ValueError:
        singular = True
    else:
        singular = False
    require(singular, 'Duplikate vor dem Invertieren entfernen')
    return {
        'two_unit_edges_and_one_weighted_edge': [[str(v) for v in row] for row in path_dtn],
        'unchanged_after_adding_pendant': True,
        'duplicated_terminal_minor_singular': singular,
    }


if __name__ == '__main__':
    print(json.dumps({'exact': exhaustive(), 'counterexamples': counterexamples()}, sort_keys=True))
