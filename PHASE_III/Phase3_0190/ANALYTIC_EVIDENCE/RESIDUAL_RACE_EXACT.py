from fractions import Fraction as Q
from itertools import product
checks = dict(race=0, rational_sphere=0, cdf=0, additive=0, countermeasure=0)
# Conditional race with strictly positive residual block energies; rates may vanish.
for l,r,i,j in product(range(1,9),repeat=4):
    w=Q(l,l+r); q=Q(i,i+j)
    tL,tR=Q(i,l),Q(j,r)
    assert (tL<tR)==(q<w) and (tL==tR)==(q==w)
    assert min(tL,tR)<=Q(i+j,l+r)<=max(tL,tR)
    assert (1-q)*w-q*(1-w)==w-q
    checks['race']+=1
# Rational points of a unit sphere: only a CDF quadrature, not isotropic measure.
def point(t):
    return (2*t/(1+t*t),(1-t*t)/(1+t*t))
def ratio(t):
    x,y=point(t); return x*x
for n in (3,7,16,31,64,127):
    levels=[Q(2*j+1,2*n) for j in range(n)]
    delta=Q(1,2**12)
    rs=[]
    for u in levels:
        lo,hi=Q(0),Q(1)
        while ratio(hi)-ratio(lo)>delta:
            mid=(lo+hi)/2
            if ratio(mid)<u:lo=mid
            else:hi=mid
        t=(lo+hi)/2;x,y=point(t)
        assert x*x+y*y==1 and x>0 and y>0
        assert abs(x*x-u)<=delta
        rs.append(x*x);checks['rational_sphere']+=1
    # Discrepancy on all jump points and both one-sided limits, hence entire interval.
    for w in [Q(0),Q(1),*rs,*levels]:
        for closed in (False,True):
            c=Q(sum(q<=w if closed else q<w for q in rs),n)
            assert abs(c-w)<=delta+Q(1,2*n)
            checks['cdf']+=1
# Scalar affine antipodal-dark equation: exhaustive small exact data.
for r,v in product(range(-8,9),repeat=2):
    if r+v==0 and r-v==0:assert r==v==0
    checks['additive']+=1
# Same second moments and exchange symmetry, different threshold laws:
# signed coordinate axes vs all sign combinations of four equal amplitudes.
axis=[tuple(Q(s) if i==j else Q(0) for i in range(4)) for j in range(4) for s in (-1,1)]
balanced=[tuple(Q(s,2) for s in signs) for signs in product((-1,1),repeat=4)]
def second(xs):return tuple(sum(x[i]*x[j] for x in xs)/len(xs) for i in range(4) for j in range(4))
assert second(axis)==second(balanced)==tuple(Q(1,4) if i==j else Q(0) for i in range(4) for j in range(4))
assert all(sum(z*z for z in x)==1 for x in axis+balanced)
assert {sum(z*z for z in x[:2]) for x in axis}=={0,1}
assert {sum(z*z for z in x[:2]) for x in balanced}=={Q(1,2)}
# Positive block thresholds and identical second moments, but not uniform ratio.
for w in (Q(1,10),Q(1,4),Q(3,4),Q(9,10)):
    assert (Q(int(Q(1,2)<w)) != w)
    checks['countermeasure']+=1
# Explicit grid bias for equal discrete clocks (same ceiling can tie distinct real times).
assert Q(1,3)<Q(2,3) and -(-Q(1,3)//1)==-(-Q(2,3)//1)==1
for name,count in checks.items():print(name, count, 'PASS')
print('TOTAL',sum(checks.values()),'counted exact checks; additional assertions passed.')
