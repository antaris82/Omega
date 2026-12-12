"""Exakte Kontrollen zu Zorn-Produkten und Kindpermutationen in CNNA Phase II.

Aufruf mit Python 3 und SymPy (geprüft mit 1.14.0): python zorn.py
Die Rechnung benötigt keine Eingabedateien. Das letzte und einzige
Ausgabeobjekt ist JSON. Bei einer verletzten Identität endet der Lauf mit Fehler.

Die Tupelordnung (a, x1, x2, x3, l1, l2, l3, d) und die beiden Kreuzterme
stammen aus LocalStar.Zorn.zmulS in LocalStar.ZornCoord. Die Rechnung mit
unabhängigen Koordinaten ist eine symbolische Gegenrechnung. Der Charaktertest
betrifft nur die tatsächlich durchlaufenen endlichen Aritäten.
"""

import json
from itertools import permutations
from math import factorial

import sympy as sp


def check(condition, message):
    if not condition:
        raise ValueError(message)


def dot(x, y):
    return sum(a * b for a, b in zip(x, y))


def cross(x, y):
    a, b, c = x
    d, e, f = y
    return b * f - c * e, c * d - a * f, a * e - b * d


def product(z, w, lam=1, mu=1):
    a, x, l, d = z[0], z[1:4], z[4:7], z[7]
    b, y, m, e = w[0], w[1:4], w[4:7], w[7]
    upper = tuple(a * yi + e * xi - mu * ci
                  for xi, yi, ci in zip(x, y, cross(l, m)))
    lower = tuple(b * li + d * mi + lam * ci
                  for li, mi, ci in zip(l, m, cross(x, y)))
    return a * b + dot(m, x), *upper, *lower, d * e + dot(l, y)


def norm(z):
    return z[0] * z[7] - dot(z[1:4], z[4:7])


def diagonal_change(z, t):
    return z[0], t * z[1], z[2], z[3], z[4] / t, z[5], z[6], z[7]


def basis_vector(index):
    return tuple(int(i == index) for i in range(8))


def coordinate_sum(z, w):
    return tuple(a + b for a, b in zip(z, w))


def check_associator():
    x1, x2, x3 = (basis_vector(i) for i in (1, 2, 3))
    left = product(product(x1, x2), x3)
    right = product(x1, product(x2, x3))
    u = tuple(a - b for a, b in zip(left, right))
    first_diagonal, second_diagonal = basis_vector(0), basis_vector(7)
    one = coordinate_sum(first_diagonal, second_diagonal)
    check(left == second_diagonal and right == first_diagonal,
          'Die Klammerungen stimmen nicht mit den Matrixeinheiten überein.')
    check(product(u, u) == one, 'Das Quadrat des Assoziators weicht von oneZ ab.')
    check(norm(u) == -1, 'Das Normvorzeichen des Assoziators stimmt nicht.')
    check(norm(first_diagonal) == norm(second_diagonal) == 0 and norm(one) == 1,
          'Der Zeuge für die fehlende Additivität von normZ scheitert.')
    return {'links': left, 'rechts': right, 'assoziator': u,
            'quadrat': product(u, u), 'norm': norm(u),
            'norm_additiv_auf_den_zwei_diagonaleinheiten': False}


def check_rational_identities(name, left, right):
    check(len(left) == len(right), f'{name}: unterschiedliche Koordinatenzahl.')
    for index, (a, b) in enumerate(zip(left, right)):
        check(sp.cancel(a - b) == 0, f'{name}: Identität für Koordinate {index} verletzt.')
    return len(left)


def check_scaled_product():
    z, w = sp.symbols('z0:8'), sp.symbols('w0:8')
    lam, mu = sp.symbols('lambda mu')
    t = sp.Symbol('t', nonzero=True)
    one = coordinate_sum(basis_vector(0), basis_vector(7))
    checks = {
        'produkt': check_rational_identities(
            'Produkttransport',
            diagonal_change(product(z, w, lam, mu), t),
            product(diagonal_change(z, t), diagonal_change(w, t), lam / t, mu * t)),
        'norm': check_rational_identities(
            'Normerhaltung', (norm(diagonal_change(z, t)),), (norm(z),)),
        'inverse': check_rational_identities(
            'Inverse', diagonal_change(diagonal_change(z, t), 1 / t), z),
        'eins': check_rational_identities(
            'Einserhaltung', diagonal_change(one, t), one),
    }
    x1, x2 = basis_vector(1), basis_vector(2)
    standard = product(x1, x2)
    rescaled = product(x1, x2, 2, sp.Rational(1, 2))
    check(standard[6] == 1 and rescaled[6] == 2,
          'Der Unterschied der etikettierten Produkte wird nicht erkannt.')
    return {'pruefungen': checks, 'anzahl_symbolischer_identitaeten': sum(checks.values()),
            'feste_koordinaten_l3_standard_und_skaliert': [int(standard[6]), int(rescaled[6])]}


def check_permutation_characters():
    # Über den Rationalen ist die Dimension der äquivarianten linearen
    # Abbildungen der Mittelwert des Produkts von Quell- und Zielcharakter.
    rows = []
    sign_twisted_sum = 0
    for b in range(1, 9):
        total = 0
        size = 0
        for perm in permutations(range(b)):
            size += 1
            fixed = sum(i == j for i, j in enumerate(perm))
            fixed_square = sum(perm[perm[i]] == i for i in range(b))
            # Für V = Nullsummenraum gilt χ_V(g) = Fix(g) − 1.
            twice_exterior = (fixed - 1) ** 2 - (fixed_square - 1)
            check(twice_exterior % 2 == 0, 'Der Außenquadrat-Charakter ist nicht ganzzahlig.')
            exterior = twice_exterior // 2
            total += exterior * fixed
            if b == 4:
                inversions = sum(x > y for i, x in enumerate(perm) for y in perm[i + 1:])
                sign_twisted_sum += (-1) ** inversions * exterior * fixed
        check(size == factorial(b) and total == 0,
              f'Vollständigkeit oder Nullität des gewöhnlichen Charakters scheitert für b={b}.')
        rows.append({'b': b, 'permutationen': size, 'charaktersumme': total})
    check(sign_twisted_sum == factorial(4), 'Positive Kontrolle mit Vorzeichentwist bei b=4 scheitert.')
    return {'gewoehnliches_ziel': rows,
            'permutationen_insgesamt': sum(row['permutationen'] for row in rows),
            'signiertes_ziel_b4_dimension': sign_twisted_sum // factorial(4)}


if __name__ == '__main__':
    result = {'sympy': sp.__version__,
              'assoziator': check_associator(),
              'skalierungen': check_scaled_product(),
              'aussenquadrat': check_permutation_characters()}
    print(json.dumps(result, ensure_ascii=False))
