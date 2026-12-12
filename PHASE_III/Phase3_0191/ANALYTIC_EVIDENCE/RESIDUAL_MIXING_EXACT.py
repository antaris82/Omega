from fractions import Fraction as Q
from itertools import product

# Independently verify the exact cross-cell reflection and two-reflection rotation.
checks=0
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def reflect(n,x):
    z=2*dot(n,x)
    return tuple(a-z*b for a,b in zip(x,n))
for i,j in product((0,1),(2,3)):
    for t in (Q(1,2),Q(1,3),Q(2,3),Q(3,4),Q(4,5)):
        a=(1-t*t)/(1+t*t); b=2*t/(1+t*t)
        n=tuple(a if l==i else b if l==j else Q(0) for l in range(4))
        u=tuple(Q(l==i) for l in range(4))
        assert dot(n,n)==1
        for x in product(map(Q,(-2,0,3)),repeat=4):
            y=reflect(n,x); z=reflect(n,reflect(u,x))
            assert dot(y,y)==dot(x,x)==dot(z,z)
            assert reflect(n,y)==x
            assert y[j]==x[j]-2*b*(a*x[i]+b*x[j])
            assert z[i]==(2*a*a-1)*x[i]-2*a*b*x[j]
            assert z[j]==2*a*b*x[i]+(2*a*a-1)*x[j]
            assert all(y[l]==z[l]==x[l] for l in range(4) if l not in (i,j))
            checks+=1
print('PASS cross-cell rotation:',checks,'exact tests')
# Affine records: opposite calibrations with arbitrary residual offset.
checks=0
for r,s,A,B in product(map(Q,(-2,0,1,3)),repeat=4):
    if not A or not B:continue
    # F_L = r+(A-r)a-r b, F_R = s-s a+(B-s)b
    for k in range(1,20):
        a=Q(k,20); b=1-a
        assert r+(A-r)*a-r*b==a*A!=0
        assert s-s*a+(B-s)*b==b*B!=0
        checks+=1
print('PASS affine segment without antipodal calibration:',checks,'exact tests')
# Clock-free finite source budget. Endpoints of the two event intervals,
# and their lengths under the conditional uniform-q comparison law.
checks=0
for w in (Q(j,24) for j in range(1,24)):
    for k in (Q(j,20) for j in range(41)):
        l=min(w,k*w); r=min(1-w,k*(1-w));
        assert l==min(1,k)*w and r==min(1,k)*(1-w)
        assert 1-l-r==max(0,1-k)
        for q in (Q(j,60) for j in range(1,60)):
            tL=q/w; tR=(1-q)/(1-w)
            assert (tL<tR)==(q<w)
            assert (tL<tR and tL<=k)==(q<w and q<=k*w)
            assert (tR<tL and tR<=k)==(q>w and q>=1-k*(1-w))
            assert (tL-tR)*w*(1-w)==q-w
            assert min(tL,tR)<=1
            for d in (Q(1,20),Q(1,4)):
                # Same-bin detection implies difference in cumulative-energy units <= d.
                if (tL//d)==(tR//d):
                    assert abs(q-w)<=d*w*(1-w)
            checks+=1
print('PASS finite-budget race and same-bin margin:',checks,'exact tests')
# Non-root of unity check illustrates (does not prove) the exact recurrence argument.
a,b=2,-3
for n in range(1,101):
    assert b%2==1 and b!=2**(n+1)
    a,b=b,-3*b-4*a
print('PASS odd numerator recurrence: 100 steps; analytic induction is separate')
