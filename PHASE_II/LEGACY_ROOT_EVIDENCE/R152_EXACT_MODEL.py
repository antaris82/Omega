from fractions import Fraction as Q
from itertools import product
from random import Random

# Infinite regular descendants below the finite support are eliminated exactly.
# A leaf with limiting value a contributes (q-1)*(v-a)^2.
checks=0
def check(b):
    global checks
    assert b
    checks+=1

def solve(q,H,g):
    levels=[[()]]+[[w for w in product(range(q),repeat=h)] for h in range(1,H+1)]
    U={():Q(0)}
    for lev in levels[1:]:
        for w in lev: U[w]=U[w[:-1]]+g.get(w,Q(0))
    a={w:Q(q-1) for w in levels[-1]}
    b={w:a[w]*U[w] for w in levels[-1]}
    for lev in reversed(levels[:-1]):
        for w in lev:
            children=[w+(i,) for i in range(q)]
            a[w]=sum((a[t]/(1+a[t]) for t in children),Q(0))
            b[w]=sum((b[t]/(1+a[t]) for t in children),Q(0))
    W={():b[()]/a[()]}
    for lev in levels[1:]:
        for w in lev: W[w]=(W[w[:-1]]+b[w])/(1+a[w])
    V={w:U[w]-W[w] for lev in levels for w in lev}
    edges=[w for lev in levels[1:] for w in lev]
    EU=sum((x*x for x in g.values()),Q(0))
    tail=(q-1)*sum((V[w]**2 for w in levels[-1]),Q(0))
    EW=sum(((W[w]-W[w[:-1]])**2 for w in edges),Q(0))+tail
    EV=sum(((V[w]-V[w[:-1]])**2 for w in edges),Q(0))+tail
    check(EW+EV==EU)
    check(Q(0)<=EV<=EU)
    cross=sum(((W[w]-W[w[:-1]])*(V[w]-V[w[:-1]]) for w in edges),Q(0))-tail
    check(cross==0)
    for lev in levels:
        check(sum((V[w]**2 for w in lev),Q(0))*(q-1)<=EV)
        for w in lev:
            check(V[w]**2*(q-1)<=EU)
    for w in edges:
        check((V[w]-V[w[:-1]])**2*(q-1)<=4*EU)
    check(sum(((V[w]-V[w[:-1]])**2 for w in g),Q(0))*(q-1)<=4*len(g)*EU)
    return EV

for q in range(2,17):
    r=solve(q,1,{(0,):Q(1)})
    check(r==Q(2,q)-Q(1,q*q))
rng=Random(152)
for H in (1,2,3):
    words=[w for h in range(1,H+1) for w in product(range(2),repeat=h)]
    for _ in range(6):
        g={w:Q(rng.randrange(-3,4),rng.randrange(1,5)) for w in words if rng.randrange(2)}
        prev=None
        for q in range(2,9):
            r=solve(q,H,g)
            if prev is not None: check(r<=prev)
            prev=r
print(f'PASS R152 model: {checks} exact rational checks; finite supports with exact infinite-cone conductance.')
