from fractions import Fraction as Q
from itertools import product

checks = 0
def check(a,b):
    global checks
    assert a == b, (a,b)
    checks += 1

def C(f): return Q(f-2,4*(f-1))
def delta(f): return Q(1,4*(f-1)*(f-2))
for f in range(3,101):
    check(C(f)-C(f-1),delta(f))
    check(sum(delta(g) for g in range(3,f+1)),C(f))
    check(Q(1,4)-C(f),Q(1,4*(f-1)))
    # Full static degree, trace coefficient, and relative resistance.
    check(Q(4,3)*C(f),C(f)/(1-Q(1,4)))
    for n in range(1,30):
        rf=Q(27*n+24,16)/C(f)
        rall=Q(27*n+24,4)
        check(rall/rf,4*C(f))
        # squared speed in resistance units, not a physical speed
        check((Q(27,16)/C(f))**2*16*C(f),Q(729,16)/C(f))
    # weighted arity channels: a rational, unnormalized dark vector
    for g in range(f+1,f+16):
        coeff={f:delta(g),g:-delta(f)}
        check(sum(delta(k)*a for k,a in coeff.items()),0)
        norm=sum(delta(k)*a*a for k,a in coeff.items())
        assert norm>0; checks+=1
        # All-arity resistance of opposite-side pairs at a common station.
        check(Q(3,4)/delta(f)+Q(3,4)/delta(g),3*((f-1)*(f-2)+(g-1)*(g-2)))
# h auto-correlation: finite sums with exact geometric remainder
for k in range(0,40):
    for N in range(1,40):
        h=lambda d: Q(-1) if d==0 else Q(1,2**d)
        s=sum(h(d)*h(d+k) for d in range(N+1))+Q(1,3*2**(2*N+k))
        check(s,Q(4,3) if k==0 else -Q(2,3*2**k))
for G in range(4,100):
    for N in (G,G+1,G+5,G+30):
        tail=sum(delta(g) for g in range(G,N+1))+Q(1,4*(N-1))
        check(tail,Q(1,4*(G-2)))
        check(4*delta(3)*Q(16,9)*tail,Q(2,9*(G-2)))
        # sum across every spatial station, with geometric tail included
        corr_norm=Q(16,9)+2*Q(4,9)*Q(1,3)
        check(corr_norm,Q(56,27))
        check(4*delta(3)*corr_norm*tail,Q(7,27*(G-2)))
        for f in (3,4,5,10,20):
            if G<=f: continue
            check(tail*Q(16,9)/(1-Q(16,9)*C(f)), Q(4,(G-2))/(9-16*C(f)))
# Finite star restriction to equal satellite potentials, exact energy.
for f in range(3,14):
    for x,y in product(range(-4,5),repeat=2):
        for d in range(4):
            check(sum(delta(g)*Q(1,4**d)*(x-y)**2 for g in range(3,f+1)),C(f)*Q(1,4**d)*(x-y)**2)
print(f'PASS {checks} exact rational checks (refinement, arity tail, and coarsening identities; not Lean tests)')
