from fractions import Fraction as Q
from random import Random
from math import ceil

# Finite exact models of the raster argument; LPO is simulated by exhaustive tests.
rng=Random(271)
checks=0

def raster(q, M, d):
    a=q[0]
    N=ceil((M-a)/d)
    assert N>=0 and max(q)<=a+N*d
    i=0
    for _ in range(N):
        found=next((j for j,v in enumerate(q) if v>a+d),None)
        if found is None:
            assert max(q)<=q[i]+d
            return i
        a+=d
        i=found
        assert a<=q[i]
    assert max(q)<=q[i]+d
    return i

for _ in range(1500):
    q=[Q(rng.randint(-25,25),rng.randint(1,9)) for _ in range(rng.randint(1,30))]
    d=Q(rng.randint(1,10),rng.randint(1,16))
    M=max(q)+Q(rng.randint(0,10),rng.randint(1,7))
    i=raster(q,M,d)
    assert all(v<=q[i]+d for v in q)
    checks+=1

near_checks=0
for _ in range(1000):
    f=[Q(rng.randint(-20,20),rng.randint(1,10)) for _ in range(rng.randint(1,25))]
    k=rng.randint(0,5)
    e=Q(1,2**k);quarter=e/4
    q=[x+quarter*Q(rng.randint(-8,8),8) for x in f]
    i=raster(q,max(f)+quarter,e/2)
    assert all(v<=f[i]+e for v in f)
    near_checks+=1
print('PASS finite rational raster:',checks,'named approximation checks:',near_checks)
