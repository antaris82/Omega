#!/usr/bin/env python3
"""Exakter endlicher Modelltest der Green-Differenzen und des Hüllenkriteriums.

Aufruf mit Python 3, unabhängig vom Arbeitsverzeichnis und ohne externe Pakete.
Der Test erzeugt über Prüfer-Codes alle gelabelten Bäume mit zwei bis fünf
Knoten. Jede Kante hat Leitwert eins. Für jeden Anker berechnet er den
Green-Kern über die Inverse der reduzierten Laplace-Matrix. Die Schnittseiten
entstehen separat durch Entfernen einer Kante und eine Erreichbarkeitssuche.

Die Orientierung ist durch die Reihenfolge der Kantenendpunkte festgelegt.
Die einfache Differenz ist der Wert am zweiten minus der Wert am ersten
Endpunkt. Geprüft werden die einfache und doppelte Green-Differenz, die
Schnittsumme einer positiven Ladungsprobe auf jeder punktierten Terminalmenge
und die Kirchhoff-Ströme dieser Probe. Ein signiertes Beispiel und ein Zyklus
prüfen die Voraussetzungen. Die Modelltests ersetzen keinen Lean-Beweis für Ω.
Die letzte Ausgabezeile enthält die Ergebnisse als JSON.
"""

from collections import Counter
from fractions import Fraction
from itertools import combinations, product
import json


def tree_from_code(code, size):
    """Dekodiere den Prüfer-Code eines Baums auf den Labels 0 bis size−1."""
    remaining_count = Counter(code)
    available = set(range(size))
    edges = []
    for vertex in code:
        leaf = min(v for v in available if remaining_count[v] == 0)
        edges.append((leaf, vertex))
        available.remove(leaf)
        remaining_count[vertex] -= 1
    edges.append(tuple(sorted(available)))
    return edges


def vertex_component(edges, start, removed):
    """Finde die Zusammenhangskomponente von start nach Entfernen von removed."""
    seen = {start}
    todo = [start]
    while todo:
        vertex = todo.pop()
        for edge in edges:
            if edge == removed or edge[::-1] == removed or vertex not in edge:
                continue
            other = edge[1] if edge[0] == vertex else edge[0]
            if other not in seen:
                seen.add(other)
                todo.append(other)
    return seen


def inverse(matrix):
    """Invertiere über rationalen Zahlen mit Gauß-Jordan-Elimination."""
    size = len(matrix)
    rows = [
        list(map(Fraction, row)) + [Fraction(i == j) for j in range(size)]
        for i, row in enumerate(matrix)
    ]
    for column in range(size):
        pivot = next(i for i in range(column, size) if rows[i][column])
        rows[column], rows[pivot] = rows[pivot], rows[column]
        denominator = rows[column][column]
        rows[column] = [value / denominator for value in rows[column]]
        for i in range(size):
            if i != column and rows[i][column]:
                factor = rows[i][column]
                rows[i] = [x - factor * y for x, y in zip(rows[i], rows[column])]
    return [row[size:] for row in rows]


def green_from_laplacian(size, edges, anchor):
    """In der geerdeten Zeile und Spalte gilt der Wert null."""
    retained = [i for i in range(size) if i != anchor]
    matrix = [
        [
            sum(i in edge for edge in edges) if i == j
            else -int((i, j) in edges or (j, i) in edges)
            for j in retained
        ]
        for i in retained
    ]
    reduced_green = inverse(matrix)
    green = [[Fraction(0) for _ in range(size)] for _ in range(size)]
    for i, u in enumerate(retained):
        for j, v in enumerate(retained):
            green[u][v] = reduced_green[i][j]
    return green


def check(condition, message):
    if not condition:
        raise AssertionError(message)


def exhaustive():
    counts = Counter()
    for size in range(2, 6):
        vertices = list(range(size))
        for code in product(vertices, repeat=size - 2):
            edges = tree_from_code(code, size)
            counts['labelled_trees'] += 1
            cuts = {edge: vertex_component(edges, edge[1], edge) for edge in edges}
            for anchor in vertices:
                green = green_from_laplacian(size, edges, anchor)
                counts['grounded_inverse_matrices'] += 1
                for edge, cut in cuts.items():
                    p, q = edge
                    for x in vertices:
                        observed = green[q][x] - green[p][x]
                        expected = int(x in cut) - int(anchor in cut)
                        check(observed == expected, ('erste Differenz', code, anchor, edge, x))
                        counts['first_differences'] += 1
                    for other_edge in edges:
                        u, v = other_edge
                        mixed = green[q][v] - green[p][v] - green[q][u] + green[p][u]
                        check(mixed == int(edge == other_edge),
                              ('zweite Differenz', code, anchor, edge, other_edge))
                        counts['double_differences'] += 1
                others = [v for v in vertices if v != anchor]
                for count in range(size):
                    for sources in combinations(others, count):
                        terminals = (anchor, *sources)
                        potential = [
                            sum((green[t][v] for t in terminals), Fraction(0))
                            for v in vertices
                        ]
                        for edge, cut in cuts.items():
                            p, q = edge
                            signed_count = sum(int(t in cut) - int(anchor in cut) for t in terminals)
                            has_both_sides = any(t in cut for t in terminals) and any(
                                t not in cut for t in terminals
                            )
                            check(potential[q] - potential[p] == signed_count,
                                  ('Schnittsumme', code, terminals, edge))
                            check(bool(signed_count) == has_both_sides,
                                  ('Gradiententräger', code, terminals, edge))
                            counts['hull_edges_and_counts'] += 1
                        for v in vertices:
                            current = sum(
                                potential[v] - potential[q if p == v else p]
                                for p, q in edges if v in (p, q)
                            )
                            expected = -len(sources) if v == anchor else int(v in sources)
                            check(current == expected, ('Kirchhoff', code, terminals, v))
                            counts['kirchhoff_residuals'] += 1
                        counts['pointed_terminal_sets'] += 1
    return dict(counts)


def counterexamples():
    """Finde den inaktiven Stamm bei gemischten Ladungen sowie R=2/3 im Dreieck."""
    branch = [(0, 1), (1, 2), (1, 3)]
    green = green_from_laplacian(4, branch, 0)
    signed = [green[2][v] - green[3][v] for v in range(4)]
    check(signed[1] - signed[0] == 0, 'Gemischte Ladungen sollten sich am Stamm auslöschen.')
    triangle = [(0, 1), (1, 2), (2, 0)]
    cyclic = green_from_laplacian(3, triangle, 0)
    check(cyclic[1][1] == Fraction(2, 3), 'Widerstand zwischen zwei Dreiecksecken')
    return {
        'signed_opposite_charges_on_siblings': [str(value) for value in signed],
        'triangle_single_edge_effective_resistance': str(cyclic[1][1]),
    }


if __name__ == '__main__':
    print(json.dumps({'exact': exhaustive(), 'counterexamples': counterexamples()}, sort_keys=True))
