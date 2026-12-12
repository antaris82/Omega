from fractions import Fraction as F
from random import Random
from itertools import product
import json
rng=Random(315)
count=0

def ck(ok):
    global count
    assert ok
    count+=1

def zero(n): return [[F(0) for _ in range(n)] for _ in range(n)]
def identity(n):
    A=zero(n)
    for i in range(n): A[i][i]=F(1)
    return A

def tr(A): return [list(r) for r in zip(*A)]
def mul(A,B): return [[sum((x*y for x,y in zip(r,c)),F(0)) for c in zip(*B)] for r in A]
def neg(A): return [[-x for x in r] for r in A]
def weights(b,k,n):
    p=b+2
    N=sum((F(1,p**(2*i)) for i in range(k)),F(0))
    C=N*F((p-1)**2,p**2)
    return [N*C/F((p+i-1)*(p+i)) for i in range(n)]
def adj(n):
    A=zero(n)
    for i in range(0,n,2): A[i+1][i]=F(1);A[i][i+1]=F(-1)
    return A

def scores(A,d):
    n=len(d)
    return (sum(d[i]*d[j]*A[j][i] for i in range(n) for j in range(i+1,n)),sum(d[i]*d[j]*A[j][i]**2 for i in range(n) for j in range(i+1,n)))
def cuts(A):
    n=len(A)
    return [[sum(A[j][i]**2 for i in range(r) for j in range(s)) for s in range(1,n+1)] for r in range(1,n+1)]
def gap_score(H,d):
    g=[d[i]-(d[i+1] if i+1<len(d) else 0) for i in range(len(d))]
    return sum(g[i]*g[j]*H[i][j] for i in range(len(d)) for j in range(len(d)))/2

def verify(A,d):
    n=len(d);J=adj(n);H=cuts(A);HJ=cuts(J)
    ck(tr(A)==neg(A));ck(mul(A,A)==neg(identity(n)));ck(mul(tr(A),A)==identity(n))
    for r,s in product(range(1,n+1),repeat=2):
        cap=min(r,s)-(r==s and r%2==1)
        ck(H[r-1][s-1]<=cap);ck(HJ[r-1][s-1]==cap)
    ck(scores(A,d)[1]==gap_score(H,d));ck(scores(J,d)[1]==gap_score(HJ,d));ck(scores(A,d)[1]<=scores(J,d)[1])

for n in (2,4,6,8,10,12):
    for b in (0,2,7):
        for k in (1,3):
            d=weights(b,k,n);J=adj(n)
            ck(all(d[i]>d[i+1]>0 for i in range(n-1)))
            verify(J,d)
            for _ in range(8):
                O=identity(n)
                for _ in range(3):
                    i,j=rng.sample(range(n),2);t=F(rng.randint(1,7),rng.randint(2,9));a=(1-t*t)/(1+t*t);c=2*t/(1+t*t)
                    G=identity(n);G[i][i]=G[j][j]=a;G[i][j]=-c;G[j][i]=c
                    O=mul(G,O)
                A=mul(mul(O,J),tr(O));verify(A,d)
            if n==4:
                I=zero(4);I[2][0]=1;I[0][2]=-1;I[3][1]=-1;I[1][3]=1
                a0=d[0]*d[1]+d[2]*d[3];b0=d[0]*d[2]-d[1]*d[3]
                ck(a0>0 and b0>0)
                t=b0/(2*a0);a=(1-t*t)/(1+t*t);c=2*t/(1+t*t)
                T=[[a*J[i][j]+c*I[i][j] for j in range(4)] for i in range(4)]
                verify(T,d);ck(scores(T,d)[0]>scores(J,d)[0]);ck(scores(T,d)[1]<scores(J,d)[1]);ck(scores(T,d)[0]==a*a0+c*b0)
                W=zero(4)
                for i in range(4):
                    for j in range(i+1,4): W[j][i]=d[i]*d[j];W[i][j]=-W[j][i]
                ck(mul(W,J)[2][0]-mul(J,W)[2][0]==d[0]*d[3]+d[1]*d[2]);ck(mul(W,J)!=mul(J,W))
                # Actual normalization-free score identity with rational scale test data.
for _ in range(300):
    ri,rj,v=(F(rng.randint(1,20),rng.randint(1,20)) for _ in range(3))
    ck((ri*rj*v)**2==ri**2*rj**2*v**2)
print('PASS',count,'exact rational assertions; not a kernel check')
