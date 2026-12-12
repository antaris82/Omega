#!/usr/bin/env python3
"""Exact reference arithmetic, not execution of Lean or the full Omega carrier."""
from fractions import Fraction as F
from itertools import product
checks = 0
def check(p):
    global checks
    assert p
    checks += 1

def first_monitored_half(a):
    # Compare powers exactly without floating point or a logarithm.
    lo, hi = 0, 1
    def half(n):
        return 2 * a.numerator**n <= a.denominator**n
    while not half(hi):
        hi *= 2
    while hi - lo > 1:
        m = (lo + hi) // 2
        if half(m): hi = m
        else: lo = m
    check(not half(lo) and half(hi))
    return hi

print('Adjacent-arity spectral plane: q, first coherent half-exit, first monitored half-survival')
for q in range(2,65):
    r=q+1
    # Actual R248/R249 depth-one scalar, independently simplified.
    lam = F(1,q*q)*F(q-1,1)*F(r-q,r-1)
    check(lam == F(q-1,q**3))
    check(0 < lam <= F(1,8) and F(1,2*q*q) <= lam < F(1,q*q))
    eta = lam*(1-lam)
    a=2*lam-1
    delta=4*eta
    check(a*a+delta==1 and F(7,4*q*q) <= delta < F(4,q*q))
    x,y=F(1),F(0)
    # D_{-1}=0, D_0=1; position recurrence reused from ActionContinuant.
    dp, dc=F(0),F(1)
    first=None
    # The first threshold must occur no later than 8q. Continue a few
    # steps after it to check the recurrence and the non-monotone readout.
    for n in range(8*q+1):
        loss=eta*y*y
        check(x*x+loss==1)
        check(loss==4*eta*dp*dp)
        check(loss <= 4*n*n*eta)
        if n <= q//4:
            check(loss <= F(1,4))
        if first is None and loss >= F(1,2):
            first=n
        if first is None:
            # After removal of the alternating sign, the rational
            # recurrence has positive first coordinate and increasing y.
            xs,ys=(-1)**n*x,(-1)**n*y
            check(xs>F(1,2) and 0<=ys<2*q)
            check(2*lam*ys < F(3,4))
            check(2*xs-2*lam*ys>F(1,4))
        if first is not None and n >= first+3:
            break
        x,y=a*x+2*eta*y,-2*x+a*y
        dp,dc=dc,2*a*dc-dp
    check(first is not None and q//4<first<=8*q)
    m=first_monitored_half(a*a)
    check(F(q*q,8)<=m<=q*q)
    # Explicit Bernoulli lower/upper lifetime witnesses.
    check((a*a)**(q*q//8)>=F(1,2))
    check(2*(a*a).numerator**(q*q)<=(a*a).denominator**(q*q))
    if q in (2,4,8,16,32,64): print(q, first, m)

# Variable schedules of exact orthogonal two-reflection steps, with a
# fixed observed rank-one projector. For each step the residual commutator
# norm equals abs(s) times the norm of the state (unit in this test).
angles=[]
for t in (F(0),F(1,7),F(1,3),F(3,4),F(-2,5),F(1)):
    x=(1-t*t)/(1+t*t); y=2*t/(1+t*t)
    c=2*x*x-1; s=-2*x*y
    check(c*c+s*s==1)
    angles.append((c,s))
for sched in product(angles,repeat=4):
    u,v=F(1),F(0); budget=F(0); m=F(1); loss=F(0)
    for c,s in sched:
        u,v=c*u-s*v,s*u+c*v
        budget+=abs(s)
        leak=s*s*m*m
        loss+=leak
        m*=c
        check(u*u+v*v==1)
        check(v*v<=budget*budget)
        check(m*m+loss==1)
        check(leak>=0)
    check(loss<=1)
# Identity is stable forever: a small defect alone cannot imply eventual escape.
check(angles[0]==(F(1),F(0)))
# A quarter-turn reverses occupancy at step two; projection at step one removes it.
u,v=F(1),F(0)
u,v=-v,u;check(v*v==1)
u,v=-v,u;check(v*v==0 and u*u==1)

# Exact rational entropy bound parameters (no logarithmic test is claimed).
for q in range(2,21):
    z2=F(q,(q-1)**2)
    for n in range(0,8):
        ztail=z2*F(1,q**n); L=(q-1)*q**n
        check(ztail==F(q,(q-1)*L) and ztail<=F(2,L))
        # One representative per selected mode; weights are arbitrary exact mass.
        for k in range(n,n+5):
            rate=(q-1)*q**k
            mass=F(3,7)
            moment=mass*rate*rate
            check(ztail*moment-mass>=0)
            check(ztail*moment-mass<=2*moment/L)
print('PASS',checks,'exact rational assertions; scalar plane and finite schedules only; no Lean execution')
