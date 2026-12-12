"""Exact rational comparison models, not evaluations of native Omega."""
from fractions import Fraction as F
from random import Random
import itertools
rng=Random(159)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mul(A,B):return [[dot(row,col) for col in zip(*B)] for row in A]
def mv(A,x):return [dot(row,x) for row in A]
def plus(x,y):return [a+b for a,b in zip(x,y)]
def scale(a,x):return [a*b for b in x]
def tr(A):return list(map(list,zip(*A)))
def solve(A,b):
    n=len(b);a=[list(row)+[v] for row,v in zip(A,b)]
    for i in range(n):
        j=next(j for j in range(i,n) if a[j][i]);a[i],a[j]=a[j],a[i]
        a[i]=scale(1/a[i][i],a[i]);
        for j in range(n):
            if j!=i:a[j]=plus(a[j],scale(-a[j][i],a[i]))
    return [r[-1] for r in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
for trial in range(120):
    n=4; I=eye(n); u=[];y=[];gamma=[]
    for i in range(n):
        t=F(rng.randint(1,4),5); a=(1-t*t)/(1+t*t);b=2*t/(1+t*t)
        t=F(rng.randint(1,4),5); c=(1-t*t)/(1+t*t);d=2*t/(1+t*t)
        u.append(scale(a,I[i])+scale(b,I[i])+[F(0)]*n)
        y.append(scale(c*b,I[i])+scale(-c*a,I[i])+scale(d,I[i]));gamma.append((c*b)**2)
    # mix the four silent directions by rational orthogonal transformations
    for _ in range(5):
        i,j=rng.sample(range(n),2);p,q=y[i],y[j];y[i]=plus(scale(F(3,5),p),scale(F(4,5),q));y[j]=plus(scale(F(-4,5),p),scale(F(3,5),q))
    U=tr(u);Y=tr(y);M=[r[:n] for r in y]; gamma=min(gamma)
    assert mul(tr(U),U)==I and mul(tr(Y),Y)==I and mul(tr(U),Y)==[[0]*n]*n
    f=[F(rng.randint(-10,10),rng.randint(1,9)) for _ in range(n)]
    x0=mv(U,f);g=solve(tr(M),scale(-1,x0[:n]));v=mv(Y,g)
    k=v[:2*n]+[F(0)]*n;x=plus(x0,k)
    assert x[:n]==[0]*n and x[2*n:]==[0]*n and mv(tr(U),x)==f
    assert dot(x0,k)==0 and dot(x,x)<=dot(f,f)/gamma
    if any(g):assert any(v[2*n:]),'nontrivial extraneous cut component expected'
print('PASS 120 exact rational silent-correction models with extraneous cut coordinates')
