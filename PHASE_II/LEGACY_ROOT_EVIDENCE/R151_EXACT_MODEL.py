from fractions import Fraction as Q
from itertools import product
from random import Random

rng = Random(151)
counts = {}

def check(kind, ok):
    assert ok, kind
    counts[kind] = counts.get(kind, 0) + 1

def words(q, depth):
    return list(product(range(q), repeat=depth))

def solve(q, depth, leaf):
    # Eliminate descendants by expressing each nonroot value as
    # alpha * parent + beta. This is independent of the mean/conductance
    # implementation in R150.
    alpha = {w: Q(0) for w in leaf}
    beta = dict(leaf)
    for h in range(depth-1, 0, -1):
        for w in words(q, h):
            children = [w+(i,) for i in range(q)]
            den = q+1-sum((alpha[v] for v in children), Q(0))
            alpha[w] = 1/den
            beta[w] = sum((beta[v] for v in children), Q(0))/den
    children = [(i,) for i in range(q)]
    values = {(): sum((beta[v] for v in children), Q(0))/(q-sum((alpha[v] for v in children), Q(0)))}
    for h in range(1, depth+1):
        for w in words(q, h):
            values[w] = alpha[w]*values[w[:-1]]+beta[w]
    return values

def extend(U, q, K, depth):
    def value(w):
        for j, c in enumerate(w):
            if c >= q:
                return U[w[:j]]
        return U[w]
    return {w: value(w) for h in range(depth+1) for w in words(K,h)}

def transfer(U, q, K, depth):
    return extend(solve(q,depth,{w:U[w] for w in words(q,depth)}),q,K,depth)

def sub(U,V):
    return {w:U[w]-V[w] for w in U}

def add(U,V):
    return {w:U[w]+V[w] for w in U}

def cross(U,V):
    return sum(((U[w]-U[w[:-1]])*(V[w]-V[w[:-1]]) for w in U if w), Q(0))

def E(U):
    return cross(U,U)

strict = 0
for K in range(2,5):
    for H in range(1,5):
        for trial in range(3):
            leaf = {w: Q(3,5) if trial == 0 else Q(rng.randrange(-9,10), rng.randrange(1,8)) for w in words(K,H)}
            U = solve(K,H,leaf)
            Z = solve(K,H,{w:Q(rng.randrange(-9,10),rng.randrange(1,8)) for w in words(K,H)})
            for h in range(H):
                for w in words(K,h):
                    incoming = U[w[:-1]]-U[w] if w else Q(0)
                    check('kirchhoff', incoming == sum((U[w]-U[w+(i,)] for i in range(K)), Q(0)))
            R = {q:transfer(U,q,K,H) for q in range(2,K+1)}
            for q in range(2,K+1):
                W = R[q]
                check('energy decomposition',E(U)==E(W)+E(sub(U,W)))
                check('idempotent',transfer(W,q,K,H)==W)
                check('orthogonality',cross(W,sub(U,W))==0)
                check('additive',transfer(add(U,Z),q,K,H)==add(W,transfer(Z,q,K,H)))
                if q<K and E(W)<E(U): strict+=1
                for r in range(q,K+1):
                    check('nested projection',transfer(R[r],q,K,H)==W)
                    check('nested projection',transfer(W,r,K,H)==W)
                    check('common-stage energy',E(transfer(W,r,K,H))==E(W))
                    for s in range(2,K+1):
                        # Upward composition from a potential in q; target s arbitrary.
                        check('up composition',transfer(transfer(W,r,K,H),s,K,H)==transfer(W,s,K,H))
                        # Downward composition from arbitrary s; target q included in r.
                        A=R[s]
                        check('down composition',transfer(transfer(A,r,K,H),q,K,H)==transfer(A,q,K,H))
            # Finite zero-boundary capacity model. Each lower window is
            # disjoint; its capacity is >= q-1. We do not infer an infinite theorem from this.
            V={w: Q(0) if len(w)==H else Q(rng.randrange(-5,6),rng.randrange(1,6)) for h in range(H+1) for w in words(K,h)}
            for h in range(H+1):
                total=sum((V[w]**2 for w in words(K,h)),Q(0))
                tail=sum(((V[w]-V[w[:-1]])**2 for w in V if len(w)>h),Q(0))
                check('level capacity',(K-1)*total<=tail)
                for q in range(2,K+1):
                    small=sum((V[w]**2 for w in words(q,h)),Q(0))
                    check('restricted sum',small<=total)
                    check('restricted mean',small/Q(q**h)<=E(V)/((K-1)*q**h))
check('strict loss exists',strict>0)
print('PASS R151:',sum(counts.values()),'exact rational checks;',strict,'strict loss cases.')
for k,v in sorted(counts.items()):print(f'  {k}: {v}')
print('Finite model only: no Lean elaboration, infinite-limit or universal-property test.')
