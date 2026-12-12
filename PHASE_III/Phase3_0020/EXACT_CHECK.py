from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(320)
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def transpose(a): return list(map(list,zip(*a)))
def mm(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def mv(a,x): return [sum(c*v for c,v in zip(row,x)) for row in a]
def sq(x): return sum(t*t for t in x)
def transfer(a): return [[a[j][i]**2 for j in range(len(a))] for i in range(len(a))]
def rectangle(t,r,s): return sum(t[i][j] for i in range(r) for j in range(s))
def score(t,d,m): return sum(d[i]*d[j]*t[i][j] for i in range(m) for j in range(m))
def blocks(s):
    n=2*len(s); a=[[F(0) for _ in range(n)] for _ in range(n)]
    for k,c in enumerate(s): a[2*k+1][2*k]=c; a[2*k][2*k+1]=-c
    return a
for n in (2,4,6,8,10):
    J=blocks([F(1)]*(n//2)); tj=transfer(J)
    Id=[[F(i==j) for j in range(n)] for i in range(n)]
    for signs in product((-1,1),repeat=n//2):
        A=blocks(list(map(F,signs))); t=transfer(A)
        check(t==tj); check(mm(transpose(A),A)==Id)
        check((all(A[i+1][i]==1 for i in range(0,n,2)))==(A==J))
        for trial in range(3):
            x=[F(rng.randint(-9,9),7) for _ in range(n)]; y=mv(A,x)
            check(sq(y)==sq(x)); check(mv(A,y)==[-v for v in x])
            for i in range(n): check(y[i]**2==x[i^1]**2)
    for trial in range(18):
        A=blocks([F(rng.randint(-4,4),4) for _ in range(n//2)])
        R=[r[:] for r in Id]
        i,j=rng.sample(range(n),2); z=F(rng.randint(1,5),7); c=(1-z*z)/(1+z*z); s=2*z/(1+z*z)
        R[i][i]=c; R[j][j]=c; R[i][j]=-s; R[j][i]=s
        check(mm(transpose(R),R)==Id)
        A=mm(mm(R,A),transpose(R)); t=transfer(A)
        check(transpose(A)==[[-a for a in row] for row in A]); check(all(sum(row)<=1 for row in t))
        for i in range(n):
            for j in range(n):
                if t[i][j]==1: check(all(t[i][k]==0 for k in range(n) if k!=j)); check(t[j][i]==1)
        for b in (0,2,7):
            p=b+2; N=1+F(1,p*p); C=N*N*F((p-1)**2,p*p)
            d=[C/F((p+i-1)*(p+i)) for i in range(n+1)]
            for m in range(1,n+1):
                deficit=score(tj,d,m)-score(t,d,m); check(deficit>=0)
                for r in range(1,m):
                    for s in range(1,m):
                        h=rectangle(tj,r,s)-rectangle(t,r,s)
                        check(h>=0); check(deficit>=(d[r-1]-d[r])*(d[s-1]-d[s])*h)
                if m%2==0 and deficit==0: check(all(t[i][j]==tj[i][j] for i in range(m) for j in range(m)))
    for a in (F(0),F(1,2),F(1)):
        A=blocks([a]*(n//2)); x=[F(1)]+[F(0)]*(n-1)
        check(sq(mv(A,x))==a*a); check((transfer(A)==tj)==(a==1))
print(f'PASS {checks} exact rational assertions; finite reference model, not Lean or global Omega')
