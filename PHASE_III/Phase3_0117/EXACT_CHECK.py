from fractions import Fraction as F
from itertools import product
from math import gcd
checks=0
def check(x):
    global checks
    assert x
    checks+=1

def lam(p,f,k):
    return F(f-p,(p+1)*(f-1))*(1-F(1,p**(2*k)))

# Universal classification is algebraic; this is a finite independent countercheck.
exceptions=[]
for p in range(2,26):
    for f in range(p+1,101):
        for k in range(1,13):
            v=lam(p,f,k)
            check(0<v<F(1,p+1))
            if f==p+1: check(v<F(1,p*(p+1)))
            if 4*v-2 in {-2,-1,0,1,2}: exceptions.append((p,f,k))
check(exceptions==[(2,6,2)])
x=lam(2,3,1)
check(x==F(1,8));a=x*(1-x);b=-x*x
check(a*a-b*b==F(3,256));check(b/a==F(-1,7));check(a>0 and a*a>b*b)
# Actual next-arity trace denominators and exact Chebyshev recurrence.
for p in range(2,12):
    for k in range(1,8):
        t=(4*lam(p,p+1,k)-2)**2-2
        B=t.denominator
        check(B>=2)
        last,now=F(2),t
        for q in range(1,31):
            check(-2<now<2)
            check((B**q)%now.denominator==0)
            check(2-now>=F(1,B**q))
            last,now=now,t*now-last
# Independent reversal count, includes repeated letters and empty words.
for L in range(9):
    for w in product(range(3),repeat=L):
        v=list(w);n=0
        for k in range(L-1):
            for i in range(L-1-k):
                v[i],v[i+1]=v[i+1],v[i];n+=1
        check(tuple(v)==w[::-1]);check(2*n==L*(L-1))
# First-return lag and limsup/Cesaro distinction in exact finite cycles.
for N in range(1,101):
    P=2*N+1
    check(sum(int(n%P==0) for n in range(1,P+1))==1)
    check(F(sum(int(n%P==0) for n in range(1,3*P+1)),3*P)==F(1,P))
    z=1
    for j in range(3*P):
        ret=(z is not None and (z+1)%P==0)
        check(ret==(j==P-2))
        z=None if z is None or ret else (z+1)%P
# Finite inputs for the one-sided shift and its exact left inverse, no loss of pairing.
for n in range(1,100):
    x=[F(i+1,n+1) for i in range(n)];y=[F((-1)**i,i+2) for i in range(n)]
    sx=[F(0)]+x;sy=[F(0)]+y
    check(sx[1:]==x);check(sum(a*b for a,b in zip(sx,sy))==sum(a*b for a,b in zip(x,y)))
# Exact first cyclic power (inverse allowed) approximating a quarter turn.
thresholds=[F(1,10),F(1,100),F(1,1000),F(1,10000)]
found={}; a,b,d=1,0,1
for n in range(1,25068):
    a,b=a+21*b,b-3*a;d*=8
    for e in thresholds:
        if e not in found:
            t=1-e*e/2
            if 7*b*b*t.denominator**2 >= t.numerator**2*d*d:
                found[e]=(n,4*n,1 if b>0 else -1)
    if len(found)==len(thresholds):break
check(found=={F(1,10):(12,48,1),F(1,100):(25,100,1),F(1,1000):(188,752,-1),F(1,10000):(25067,100268,1)})
for e,(n,L,sign) in found.items():
    print(f'Quarter-turn cyclic first hit: epsilon={e}, power={sign*n}, elementary length={L}')
print(f'PASS {checks} exact rational/integer checks; no infinite-dimensional or kernel claim')
