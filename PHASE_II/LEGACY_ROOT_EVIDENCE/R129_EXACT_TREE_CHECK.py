from fractions import Fraction as F
from itertools import product


def words(q, h):
    return [w for d in range(h + 1) for w in product(range(q), repeat=d)]


def solve(q, h, boundary):
    vertices = words(q, h)
    inside = [v for v in vertices if len(v) < h]
    indices = {v: i for i, v in enumerate(inside)}
    a = [[F(0) for _ in range(len(inside) + 1)] for _ in inside]
    for v, i in indices.items():
        neighbours = ([v[:-1]] if v else []) + [v + (c,) for c in range(q)]
        a[i][i] = F(len(neighbours))
        for t in neighbours:
            if t in indices:
                a[i][indices[t]] -= 1
            else:
                a[i][-1] += boundary(t)
    for j in range(len(inside)):
        pivot = next(i for i in range(j, len(inside)) if a[i][j])
        a[j], a[pivot] = a[pivot], a[j]
        p = a[j][j]
        a[j] = [x / p for x in a[j]]
        for i in range(len(inside)):
            if i != j and a[i][j]:
                p = a[i][j]
                a[i] = [x - p * y for x, y in zip(a[i], a[j])]
    u = {v: a[i][-1] for v, i in indices.items()}
    u.update({v: boundary(v) for v in vertices if len(v) == h})
    return u


def energy(q, h, u, v):
    return sum((u[w] - u[w + (c,)]) * (v[w] - v[w + (c,)])
               for w in words(q, h - 1) for c in range(q))


def boundary_mode(prefix, amplitude):
    n = len(prefix)
    return lambda w: F(amplitude[w[n]]) if w[:n] == prefix else F(0)


checks = 0
for q in (2, 3, 4):
    for h in range(1, 5):
        for n in range(h):
            prefix = (0,) * n
            a = (1, -1) + (0,) * (q - 2)
            u = solve(q, h, boundary_mode(prefix, a))
            e = energy(q, h, u, u)
            expected = F(q - 1, q) * sum(x * x for x in a) / (1 - F(1, q ** (h - n)))
            assert e == expected, (q, h, n, e, expected)
            norm = F(sum(x * x for x in a), q ** (n + 1))
            assert e / norm == F((q - 1) * q ** n, 1) / (1 - F(1, q ** (h - n)))
            checks += 2
        if h >= 2:
            a = (1, -1) + (0,) * (q - 2)
            outer = solve(q, h, boundary_mode((), a))
            inner = solve(q, h, boundary_mode((0,), a))
            assert energy(q, h, outer, inner) == 0
            checks += 1
for q in (1, 2, 3, 4):
    for h in range(1, 9):
        resistance = sum((F(1, q ** k) for k in range(1, h + 1)), F(0))
        conductance = 1 / resistance
        expected = F(1, h) if q == 1 else F(q - 1, 1) / (1 - F(1, q ** h))
        assert conductance == expected
        checks += 1
print(f"PASS: {checks} exact checks; finite rooted unit-edge tree, free root, fixed leaf values; no incoming edge")
