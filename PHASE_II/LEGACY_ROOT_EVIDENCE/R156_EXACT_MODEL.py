from fractions import Fraction as Q
from itertools import product
from random import Random

checks = 0

def check(p):
    global checks
    assert p
    checks += 1

def binary_or_q_mode_on_r_descendant(w, q):
    value = Q(1) - Q(1,q)
    for c in w:
        if c >= q:
            break
        value = 1-(1-value)/q
    return value

def solve(r, H, boundary):
    levels = [[tuple(w) for w in product(range(r), repeat=d)] for d in range(H+1)]
    profiles = {}
    for w in levels[H]:
        profiles[w] = (None, boundary(w))
    for level in reversed(levels[:-1]):
        for w in level:
            branches = []
            for i in range(r):
                g, v = profiles[w+(i,)]
                c = Q(1) if g is None else g/(1+g)
                branches.append((c,v))
            g = sum(c for c,v in branches)
            profiles[w] = (g, sum(c*v for c,v in branches)/g)
    U = {(): profiles[()][1]}
    for level in levels[1:]:
        for w in level:
            g, v = profiles[w]
            U[w] = v if g is None else (U[w[:-1]] + g*v)/(1+g)
    for level in levels[:-1]:
        for w in level:
            children = sum(U[w+(i,)] for i in range(r))
            check(children == r*U[w] if not w else children+U[w[:-1]] == (r+1)*U[w])
    for w in levels[-1]:
        check(U[w] == boundary(w))
    return U, levels

counterexamples = 0
for q in range(2,5):
    for r in range(q+1,7):
        for H in range(1,5):
            f = lambda w: binary_or_q_mode_on_r_descendant(w,q)
            W, levels = solve(r,H,f)
            expected_drop = Q(q-1,q*r)
            expected_mean = Q(q-1,q) + Q(q-1,q*(r-1))*(1-Q(1,r**H))
            check(W[()] == expected_mean)
            check(sum(f(w) for w in levels[-1])/r**H == expected_mean)
            for i in range(q,r):
                check(W[()]-W[(i,)] == expected_drop)
                check(expected_drop > 0)
            V = {w:f(w)-W[w] for w in W}
            def cross(X,Y):
                return sum((X[w[:-1]]-X[w])*(Y[w[:-1]]-Y[w]) for level in levels[1:] for w in level)
            U = {w:f(w) for w in W}
            check(cross(W,V) == 0)
            check(cross(U,U) == cross(W,W)+cross(V,V))
            counterexamples += 1

rng = Random(156)
for _ in range(200):
    xs = [Q(rng.randrange(-20,21),rng.randrange(1,21)) for i in range(24)]
    ys = [Q(rng.randrange(-20,21),rng.randrange(1,21)) for i in range(24)]
    scalar = Q(rng.randrange(-20,21),rng.randrange(1,21))
    dot = lambda a,b: sum(x*y for x,y in zip(a,b))
    sx = [scalar*x for x in xs]
    sy = [scalar*y for y in ys]
    check(dot(sx,ys)==scalar*dot(xs,ys))
    check(dot(xs,sy)==scalar*dot(xs,ys))
    check(dot(sx,sx)==scalar**2*dot(xs,xs))
    for k in range(12):
        retained = set(range(k))
        tail = sum(x*x for i,x in enumerate(xs) if i not in retained)
        scaled_tail = sum(x*x for i,x in enumerate(sx) if i not in retained)
        check(scaled_tail == scalar**2*tail)
        bound = abs(scalar**2)+1
        check(scaled_tail <= bound*tail)
print(f'PASS R156 exact rational model: {checks} checks; {counterexamples} finite ternary/higher-arity overlap cases with nonzero omitted-edge drop.')
print('Counterexample finite cuts: q=2, r=3, omitted child-edge drop in target projection = 1/6 for every tested depth 1..4.')
print('Finite model evidence, not a Lean proof of an infinite-sector counterexample.')
