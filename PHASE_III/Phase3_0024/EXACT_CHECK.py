from fractions import Fraction as F
from itertools import product
count=0
def check(p):
    global count
    assert p
    count+=1
for k in range(1,9):
    gap=F(1,2**k)
    error=gap/2
    threshold=-1+gap
    check(2*gap<2)
    for a in (-1,1):
        for t in range(-32,33):
            q=a+error*F(t,32)
            b=q>=threshold
            check(abs(q-a)<=error)
            check(b==(a==1))
            check((1 if b else -1)==a)
    check(threshold-error< threshold <= threshold+error)
    check(-1 < threshold < 1)
# The squared norm of the difference of two signed block actions.
for n in range(1,6):
    x=[F(i+1,i+2)*(-1)**i for i in range(2*n)]
    for s,t in product(product((-1,1),repeat=n),repeat=2):
        a=[s[i//2]*(-x[i+1] if i%2==0 else x[i-1]) for i in range(2*n)]
        b=[t[i//2]*(-x[i+1] if i%2==0 else x[i-1]) for i in range(2*n)]
        check(sum((u-v)**2 for u,v in zip(a,b))==4*sum(x[i]**2 for i in range(2*n) if s[i//2]!=t[i//2]))
# Quaternionic path on a finite truncation of V: rotate first two pairs, leave tail J.
for n in (4,6,8,10):
    def J(v):return [(-v[i+1] if i%2==0 else v[i-1]) for i in range(n)]
    def I(v):return [-v[2],v[3],v[0],-v[1]]+[F(0)]*(n-4)
    def T(v,a,b):return [a*j+b*i if k<4 else j for k,(j,i) in enumerate(zip(J(v),I(v)))]
    for t0 in range(41):
        t=F(t0,40);u=1-t; den=u*u+t*t
        a=(u*u-t*t)/den;b=2*u*t/den
        check(a*a+b*b==1)
        cols=[T([F(i==j) for i in range(n)],a,b) for j in range(n)]
        for i,j in product(range(n),repeat=2):
            check(cols[j][i]==-cols[i][j])
            check(sum(cols[i][k]*cols[j][k] for k in range(n))==int(i==j))
        for j in range(n):check(T(cols[j],a,b)==[-F(i==j) for i in range(n)])
        if 0<t<1:check(cols[0][2]!=0)
        if t==0:check(cols==[J([F(i==j) for i in range(n)]) for j in range(n)])
        if t==1:
            for j in range(n):check(cols[j]==[(-z if i<4 else z) for i,z in enumerate(J([F(i==j) for i in range(n)]))])
print(f'PASS {count} exact rational assertions; finite reference model, not Lean or global Omega')
