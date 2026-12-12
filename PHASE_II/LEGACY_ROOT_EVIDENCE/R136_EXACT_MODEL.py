from fractions import Fraction as F
from itertools import product
from random import Random
from functools import lru_cache

# Independent finite selected tree model, forward-order words. Each omitted
# side subtree is held constant. Incoming root edge has zero drop. This is
# not a check against the actual Lean finite response solver.
checks = 0
def check(value):
    global checks
    assert value
    checks += 1

@lru_cache(None)
def words(q, n):
    return tuple(product(range(q), repeat=n))

def coeff(q, d, f):
    means = {d: f}
    for j in range(d - 1, -1, -1):
        means[j] = {u: sum((means[j+1][u+(c,)] for c in range(q)), F(0))/q for u in words(q,j)}
    return means[0][()], {u: tuple(means[j+1][u+(c,)] - means[j][u] for c in range(q))
                          for j in range(d) for u in words(q,j)}

def harmonic(q, const, blocks, w, H=None):
    result = const
    for n,c in enumerate(w):
        u = w[:n]
        if u not in blocks: continue
        a = blocks[u][c]
        prof = 1-F(1,q**(len(w)-n))
        if H is not None:
            prof /= 1-F(1,q**(H-n))
        result += a*prof
    return result

def energy(U,V,q,H):
    return sum(((U[w] - U[w[:-1]])*(V[w]-V[w[:-1]]) for j in range(1,H+1) for w in words(q,j)), F(0))

def boundary_pair(q, A,B):
    return sum((F(q-1,q)*sum((a*b for a,b in zip(A[u],B[u])),F(0)) for u in A),F(0))

def diagonal_pair(q, A,B):
    return sum(((q-1)*q**len(u)*F(1,q**(len(u)+1))*sum((a*b for a,b in zip(A[u],B[u])),F(0)) for u in A),F(0))

rng = Random(136)
for q in (2,3,4):
    for d in range(4):
        for trial in range(4):
            f = {w: F(rng.randrange(-12,13),rng.randrange(1,7)) for w in words(q,d)}
            g = {w: F(rng.randrange(-12,13),rng.randrange(1,7)) for w in words(q,d)}
            a,A = coeff(q,d,f); b,B = coeff(q,d,g)
            s,S = coeff(q,d,{w:f[w]+g[w] for w in f})
            check(s == a+b)
            for u in A:
                check(sum(A[u]) == 0 and sum(B[u]) == 0)
                check(S[u] == tuple(x+y for x,y in zip(A[u],B[u])))
            for w in f:
                check(a+sum((A[w[:j]][w[j]] for j in range(d)),F(0)) == f[w])
            check(boundary_pair(q,A,B)==diagonal_pair(q,A,B))
            check(boundary_pair(q,A,A)>=0)
            check(boundary_pair(q,S,S)==boundary_pair(q,A,A)+2*boundary_pair(q,A,B)+boundary_pair(q,B,B))
            H = max(1,d+1)
            verts = [w for j in range(H+1) for w in words(q,j)]
            U={w:harmonic(q,a,A,w) for w in verts}; V={w:harmonic(q,b,B,w) for w in verts}
            # Finite restriction of the infinite candidates.
            for w in verts:
                check(harmonic(q,s,S,w)==U[w]+V[w])
                if len(w)<H:
                    parent=U[w[:-1]] if w else U[w]
                    check(parent+sum(U[w+(c,)] for c in range(q))==(q+1)*U[w])
            exact_cut=sum((F(q-1,q)*(1-F(1,q**(H-len(u))))*sum(x*y for x,y in zip(A[u],B[u])) for u in A),F(0))
            check(energy(U,V,q,H)==exact_cut)
            # Different finite problem: fixed leaf values after refinement.
            X={w:harmonic(q,a,A,w,H) for w in verts}; Y={w:harmonic(q,b,B,w,H) for w in verts}
            for w in words(q,H): check(X[w]==f[w[:d]])
            for w in verts:
                if len(w)<H:
                    parent=X[w[:-1]] if w else X[w]
                    check(parent+sum(X[w+(c,)] for c in range(q))==(q+1)*X[w])
            cut_form=sum((F(q-1,q)/(1-F(1,q**(H-len(u))))*sum(x*y for x,y in zip(A[u],B[u])) for u in A),F(0))
            check(energy(X,Y,q,H)==cut_form)
            check(energy(X,X,q,H)>=boundary_pair(q,A,A))
            # Finite Dirichlet cross-term against a genuine zero-leaf test.
            Z={w:(F(rng.randrange(-3,4)) if len(w)<H else F(0)) for w in verts}
            check(energy(X,Z,q,H)==0)
            W={w:X[w]+Z[w] for w in verts}
            check(energy(W,W,q,H)==energy(X,X,q,H)+energy(Z,Z,q,H))
print(f'PASS R136: {checks} exact rational finite regular-tree assertions; no Lean or infinite-DtN validation.')
