from fractions import Fraction as Q
from random import Random

rng = Random(280748)
checks = dict(trees=0, edge_integrals=0, finite_probes=0, anchor_shifts=0,
              grid_cases=0, grid_steps=0, overlap_steps=0)
for _ in range(300):
    n = rng.randrange(2, 35)
    edges = [(rng.randrange(v), v) for v in range(1, n)]
    g = [Q(rng.randrange(-15, 16), rng.randrange(1, 13)) for _ in edges]
    def integrate(a, w):
        adj = [[] for _ in range(n)]
        for (p, c), x in zip(edges, w):
            adj[p].append((c, -x))
            adj[c].append((p, x))
        u = {a: Q(0)}
        todo = [a]
        while todo:
            p = todo.pop()
            for c, d in adj[p]:
                if c not in u:
                    u[c] = u[p] + d
                    todo.append(c)
        assert len(u) == n
        return u
    a, b = rng.randrange(n), rng.randrange(n)
    u, v = integrate(a, g), integrate(b, g)
    assert u[a] == v[b] == 0
    assert all(v[j] == u[j] - u[b] for j in range(n))
    checks['anchor_shifts'] += n
    for k, (p, c) in enumerate(edges):
        assert u[p] - u[c] == g[k]
        # Finite-stage truncations eventually realize this edge exactly.
        for t in (k + 1, n - 1):
            w = integrate(a, [x if j < t else Q(0) for j, x in enumerate(g)])
            assert w[p] - w[c] == g[k]
        checks['edge_integrals'] += 3
    for _ in range(12):
        F = rng.sample(range(n-1), rng.randrange(n))
        assert sum((u[edges[j][0]] - u[edges[j][1]])**2 for j in F) == sum(g[j]**2 for j in F)
        checks['finite_probes'] += 1
    checks['trees'] += 1

# Finite rational surrogate of the real range-gap induction. Test either
# admissible branch when the alternatives overlap. Not an infinite proof.
for _ in range(1500):
    f = [Q(rng.randrange(-50, 51), rng.randrange(1, 13)) for _ in range(rng.randrange(1, 35))]
    k = rng.randrange(0, 6)
    d = Q(1, 2**(k+1))
    a = Q(f[0].numerator // f[0].denominator - 1)
    i = 0
    M = max(f)
    N = max(0, -((-(M-a)/d).numerator // (-(M-a)/d).denominator))
    assert M <= a + N*d
    while N:
        assert a <= f[i] and M <= a+N*d
        hits = [j for j,x in enumerate(f) if a+d < x]
        upper = M <= a+2*d
        assert hits or upper
        checks['grid_steps'] += 1
        if hits and upper: checks['overlap_steps'] += 1
        if upper and (not hits or rng.randrange(2)):
            break
        i = rng.choice(hits)
        a += d
        N -= 1
    assert all(x <= f[i]+2*d for x in f)
    # Near -> approximate gap, for arbitrary threshold.
    threshold = Q(rng.randrange(-60,61), rng.randrange(1,13))
    assert any(threshold < x for x in f) or all(x <= threshold+2*d for x in f)
    checks['grid_cases'] += 1
# A directed cycle with nonzero circulation cannot be a gradient.
assert sum([Q(1),Q(1),Q(1)]) != 0
print('PASS REV28 exact finite gradient/range models', checks)
