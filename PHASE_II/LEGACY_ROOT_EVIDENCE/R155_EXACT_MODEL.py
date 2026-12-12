from fractions import Fraction as Q
from itertools import product
from random import Random

checks = 0

def check(p):
    global checks
    assert p
    checks += 1


def add(x,y): return tuple(a+b for a,b in zip(x,y))
def neg(x): return tuple(-a for a in x)
def sub(x,y): return add(x,neg(y))
def pair(x,y): return sum((a*b for a,b in zip(x,y)),Q(0))
def energy(x): return pair(x,x)
def eps(k): return Q(1,2**k)

# Nested named approximations of six-dimensional gradient data. Outer and
# inner moduli are explicit; the diagonal is sampled with the same shifts as G548.
rng = Random(155)
for _ in range(32):
    v=tuple(Q(rng.randint(-4,4),3) for _ in range(6))
    w=tuple(Q(rng.randint(-1,1),8) for _ in v)
    z=tuple(Q(rng.randint(-1,1),8) for _ in v)
    def outer(n): return add(v,tuple(a*eps(n) for a in w))
    def stage(n,m): return add(outer(n),tuple(a*eps(m) for a in z))
    for k in range(7):
        for n,m in product(range(k+4,k+7),repeat=2):
            check(energy(sub(outer(n),outer(m)))<=eps(k+4))
            check(energy(sub(stage(n,n),outer(n)))<=eps(n))
            d=sub(stage(n,n),stage(m,m))
            for F in (range(6), [0,2,4], [1,3], []):
                check(energy(tuple(d[i] for i in F))<=eps(k))
        for n in range(k+6,k+9):
            check(energy(sub(v,outer(n)))<=eps(k))
        check(16*eps(k+4)==eps(k))

# Independent finite weighted Dirichlet solve with an eliminated infinite
# regular continuation (leaf conductance q-1). Weighted extended gradients
# include the final edge to the imposed asymptotic value. Boundary coordinates
# are held fixed and all internal voltages, including the root, are free.
def solve(q,d,terminal):
    layers=[list(product(range(q),repeat=h)) for h in range(d+1)]
    C={w:Q(q-1) for w in layers[-1]}; P=dict(terminal)
    for layer in reversed(layers[:-1]):
        for w in layer:
            kids=[w+(i,) for i in range(q)]
            weights=[C[t]/(1+C[t]) for t in kids]
            C[w]=sum(weights,Q(0)); P[w]=sum((c*P[t] for c,t in zip(weights,kids)),Q(0))/C[w]
    W={():P[()]}
    for layer in layers[1:]:
        for w in layer: W[w]=(W[w[:-1]]+C[w]*P[w])/(1+C[w])
    return W

for q,d in product(range(2,6),range(1,4)):
    layers=[list(product(range(q),repeat=h)) for h in range(d+1)]
    nodes=[w for layer in layers for w in layer]; leaves=layers[-1]
    def cross(U,T,V,S):
        return sum(((U[w]-U[w[:-1]])*(V[w]-V[w[:-1]]) for w in nodes if w),Q(0)) + (q-1)*sum(((T[w]-U[w])*(S[w]-V[w]) for w in leaves),Q(0))
    for _ in range(12):
        U={w:Q(rng.randint(-7,7),3) for w in nodes}; T={w:Q(rng.randint(-5,5),4) for w in leaves}
        V={w:Q(rng.randint(-7,7),5) for w in nodes}; S={w:Q(rng.randint(-5,5),6) for w in leaves}
        W=solve(q,d,T); Z=solve(q,d,S)
        R={w:U[w]-W[w] for w in nodes}; T0={w:Q(0) for w in leaves}
        check(cross(U,T,U,T)==cross(W,T,W,T)+cross(R,T0,R,T0))
        check(cross(R,T0,Z,S)==0)
        check(solve(q,d,T)==W)
        check(solve(q,d,{w:T[w]+S[w] for w in leaves})=={w:W[w]+Z[w] for w in nodes})
        sumU={w:U[w]+V[w] for w in nodes}; sumT={w:T[w]+S[w] for w in leaves}
        check((cross(sumU,sumT,sumU,sumT)-cross(U,T,U,T)-cross(V,S,V,S))/2==cross(U,T,V,S))
        check(cross(U,T,V,S)==cross(V,S,U,T))
        for p in ((),nodes[-1]):
            shift=U[p]; Up={w:U[w]-shift for w in nodes}; Tp={w:T[w]-shift for w in leaves}
            check(cross(Up,Tp,Up,Tp)==cross(U,T,U,T))
            check(solve(q,d,Tp)=={w:W[w]-shift for w in nodes})
print(f'PASS R155 exact rational model: {checks} checks; named diagonal budgets, finite weighted Green projections, polarization, additivity, gauge invariance.')
