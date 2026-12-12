from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(148)
checks = 0

def check(p):
    global checks
    assert p
    checks += 1

def path_drop(grad, w):
    return sum((grad.get((w[:i], w[i]), Q(0)) for i in range(len(w))), Q(0))

def potential(grad, root, anchor, w):
    return anchor + path_drop(grad, root) - path_drop(grad, w)

def edge_energy(g, edges):
    return sum((g.get(e, Q(0))**2 for e in edges), Q(0))

for q in (2, 3, 4):
    r = q + 1
    nodes = [w for d in range(4) for w in product(range(r), repeat=d)]
    edges = [(w, c) for w in nodes for c in range(r)]
    root = (1,)
    for trial in range(16):
        U = {e: Q(rng.randint(-8,8), 2**rng.randint(2,8)) for e in rng.sample(edges, 20)}
        rootval = Q(rng.randint(-100,100), 37)
        for n in range(5):
            tol = Q(1,4**n)
            cut = set(U)
            # A nonconnected cut, with arbitrary omitted low-energy primitive edges.
            for e in sorted(U, key=lambda e: (abs(U[e]),e)):
                rest = set(U)-cut | {e}
                if edge_energy(U, rest) <= tol/2:
                    cut.remove(e)
            step = tol / (2*(len(cut)+1))
            V = {e: (U[e]//step)*step for e in cut}
            a = (rootval//step)*step
            check((a-rootval)**2 <= tol)
            check(edge_energy(U, set(U)-cut) <= tol/2)
            check(sum((U[e]-V[e])**2 for e in cut) <= tol/2)
            check(potential(V, root, a, root) == a)
            for _ in range(8):
                probe = set(rng.sample(edges, min(len(edges), 25))) | set(rng.sample(list(U), 6))
                err = sum(((potential(V,root,a,e[0])-potential(V,root,a,e[0]+(e[1],))) -
                           (potential(U,root,rootval,e[0])-potential(U,root,rootval,e[0]+(e[1],))))**2 for e in probe)
                exact = sum((U.get(e,Q(0))-V[e])**2 for e in probe & cut) + edge_energy(U, probe-cut)
                check(err == exact)
                check(err <= tol)
            # Direct support depth, sufficient in this finite rooted model. The Lean
            # proof uses a more conservative finite-height bound on the rootless tree.
            d = max((len(w)+1 for w,c in cut), default=0)
            for _ in range(8):
                w = root + tuple(rng.randrange(q) for _ in range(d))
                v = w + tuple(rng.randrange(q) for _ in range(rng.randrange(1,7)))
                check(potential(V,root,a,w) == potential(V,root,a,v))
                e = (v,rng.randrange(q))
                check(potential(V,root,a,v) == potential(V,root,a,v+(e[1],)))
            # Anchor changes affect zero primitive gradient, but are observable at the root.
            check(potential(V,root,a+1,root)-potential(V,root,a,root)==1)
            for e in sorted(cut)[:3]:
                check(potential(V,root,a,e[0])-potential(V,root,a,e[0]+(e[1],))==V[e])
# Empty support: every sector level has the same constant, including nonzero anchor.
for q in (2,3,4):
    for x in (Q(0),Q(5,7),Q(-7,3)):
        for w in product(range(q),repeat=3):
            check(potential({},(1,),x,(1,)+w)==x)
print(f'PASS R148: {checks} exact rational model checks (arbitrary finite primitive cuts, error partition, anchor, cylinder stability).')
print('Finite rooted models with zero exterior gradients; no Lean elaboration or infinite-tree validation.')
