from fractions import Fraction as Q
from math import isqrt
from collections import Counter

checks = 0
# Exact rational finite pulse trains. The targets are deliberately prescribed:
# this is an identifiability control, not a derivation of a preparation law.
for N in (16,64,256,1024):
    M = 1024
    a, b, targets, observed = [], [], [], []
    for i in range(N):
        q = Q(2*i+1, 2*N)
        u = Q(isqrt((M*M*q.numerator)//q.denominator),M)
        v = Q(isqrt((M*M*(1-q).numerator)//(1-q).denominator),M)
        assert 0 <= q-u*u <= Q(2,M)
        assert 0 <= 1-q-v*v <= Q(2,M)
        e=u*u+v*v
        assert e >= 1-Q(4,M)
        f=u*u/e
        assert abs(f-q)<=Q(2,M-4)
        a.append(u/N); b.append(v/N); targets.append(q); observed.append(f)
        checks += 4
    # A finite bank shift can deliver these coordinates in order, preserving
    # total energy and accumulating only new orthogonal packets.
    remaining=sum(x*x+y*y for x,y in zip(a,b)); total=remaining; captured=Q(0)
    assert total<=Q(1,N)
    for x,y in zip(a,b):
        new=x*x+y*y
        captured+=new;remaining-=new
        assert captured+remaining==total and remaining>=0
        checks+=1
    assert remaining==0
    assert all(x*x/(x*x+y*y)==f for x,y,f in zip(a,b,observed))
    counts=Counter(observed);cdf=0;err=Q(0)
    for f,m in sorted(counts.items()):
        err=max(err,abs(Q(cdf,N)-f),abs(Q(cdf+m,N)-f));cdf+=m
    assert err <= Q(1,2*N)+Q(2,M-4)
    print(f'N={N}: energy={total}, exact CDF error={err} ({float(err):.8f}), bound={Q(1,2*N)+Q(2,M-4)}')
# Orthogonal vs coherent addition in a single cell, and energy invariance of
# the actual rational cross-cell rotations from 0191.
for i in range(-8,9):
 for j in range(-8,9):
  a,b=Q(i,7),Q(j,5)
  assert (a+b)**2==a*a+b*b+2*a*b
  x,y=(-7*a-24*b)/25,(24*a-7*b)/25
  assert x*x+y*y==a*a+b*b
  checks+=2
# Exact tail budget for geometric two-lane streams: square amplitudes <=4^-n.
for N in range(1,129):
 s=sum((Q(1,4)**(i+1) for i in range(N)),Q(0))
 assert s==Q(1,3)*(1-Q(1,4)**N)
 assert s<Q(1,3)
 checks+=2
print(f'PASS {checks} exact rational checks. No autonomous law, kernel, or spectral theorem claimed.')
