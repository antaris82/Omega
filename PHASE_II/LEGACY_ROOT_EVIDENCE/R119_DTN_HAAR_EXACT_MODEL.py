from fractions import Fraction as F
from itertools import product


def check(q, depth, level):
    vertices = [w for d in range(depth) for w in product(range(q), repeat=d)]
    index = {v: i for i, v in enumerate(vertices)}
    count = len(vertices)
    rows = [[F(0) for _ in range(count + 1)] for _ in range(count)]
    prefix = (0,) * level

    def boundary(w):
        if w[:level] != prefix:
            return F(0)
        return F(1) if w[level] == 0 else F(-1) if w[level] == 1 else F(0)

    for vertex in vertices:
        i = index[vertex]
        if vertex:
            rows[i][i] += 1
            rows[i][index[vertex[:-1]]] -= 1
        for child in range(q):
            nxt = vertex + (child,)
            rows[i][i] += 1
            if len(nxt) == depth:
                rows[i][-1] += boundary(nxt)
            else:
                rows[i][index[nxt]] -= 1

    for j in range(count):
        pivot = next(i for i in range(j, count) if rows[i][j])
        rows[j], rows[pivot] = rows[pivot], rows[j]
        factor = rows[j][j]
        rows[j] = [x / factor for x in rows[j]]
        for i in range(j + 1, count):
            factor = rows[i][j]
            if factor:
                rows[i] = [a - factor * b for a, b in zip(rows[i], rows[j])]

    solution = [F(0)] * count
    for i in range(count - 1, -1, -1):
        solution[i] = rows[i][-1] - sum(
            rows[i][j] * solution[j] for j in range(i + 1, count)
        )

    predicted = F((q - 1) * q**level) / (1 - F(1, q ** (depth - level)))
    for leaf in product(range(q), repeat=depth):
        normalized_flux = q**depth * (boundary(leaf) - solution[index[leaf[:-1]]])
        assert normalized_flux == predicted * boundary(leaf)
    return predicted


if __name__ == '__main__':
    checked = 0
    for q in (2, 3, 4):
        for depth in range(1, 4):
            for level in range(depth):
                value = check(q, depth, level)
                print(f'q={q} depth={depth} level={level} eigenvalue={value}')
                checked += 1
    print(f'PASS: {checked} exact finite models; not an Omega or Lean proof')
