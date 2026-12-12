from fractions import Fraction as F
from random import Random
rng=Random(317); count=0

def check(x):
    global count
    assert x
    count+=1

def mv(A,v): return [sum(a*b for a,b in zip(row,v)) for row in A]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def mm(A,B): return [[dot(row,col) for col in zip(*B)] for row in A]
def tr(A): return list(map(list,zip(*A)))
def skew_kernel(B):
    n=len(B); assert n%2==1
    check(all(B[i][j]==-B[j][i] for i in range(n) for j in range(n)))
    if all(x==0 for x in B[0]): return [F(1)]+[F(0)]*(n-1)
    a=0;b=next(j for j in range(1,n) if B[a][j]);p=B[a][b]; I=[j for j in range(n) if j not in (a,b)]
    C=[[B[i][j]+B[i][a]*B[b][j]/p-B[i][b]*B[a][j]/p for j in I] for i in I]
    y=skew_kernel(C);v=[F(0)]*n
    for i,x in zip(I,y):v[i]=x
    v[a]=sum(B[b][j]*v[j] for j in I)/p
    v[b]=-sum(B[a][j]*v[j] for j in I)/p
    check(any(v));check(all(x==0 for x in mv(B,v)))
    return v

def J(n,scales=None):
    scales=scales or [F(1)]*(n//2)
    A=[[F(0)]*n for _ in range(n)]
    for i,c in enumerate(scales): A[2*i+1][2*i]=c; A[2*i][2*i+1]=-c
    return A

def hh(n):
    v=[F(rng.randint(-3,3)) for _ in range(n)];v[0]=1;s=dot(v,v)
    return [[F(i==j)-2*v[i]*v[j]/s for j in range(n)] for i in range(n)]

def H(A,r,s): return sum(A[j][i]**2 for i in range(r) for j in range(s))
def score(A,d):return sum(d[i]*d[j]*A[j][i]**2 for i in range(len(d)) for j in range(len(d)))
for n in range(1,14,2):
    for trial in range(30):
        A=[[F(0)]*n for _ in range(n)]
        for i in range(n):
            for j in range(i+1,n):
                A[i][j]=F(rng.randint(-3,3),rng.randint(1,5)) if trial%3 or i>0 else F(0)
                A[j][i]=-A[i][j]
        v=skew_kernel(A);check(any(v));check(all(x==0 for x in mv(A,v)))
for n in range(2,13,2):
    JJ=J(n)
    for r in range(n+1):
        for s in range(n+1):check(H(JJ,r,s)==min(r,s)-(r==s and r%2==1))
    for trial in range(10):
        U=mm(hh(n),hh(n));A=mm(mm(U,J(n,[F(rng.randint(-5,5),5) for _ in range(n//2)])),tr(U))
        for r in range(n+1):
            for s in range(n+1):check(H(A,r,s)<=H(JJ,r,s))
        for m in range(1,n+1):
            d=[F(1,(2+i)*(3+i)) for i in range(m)];g=[d[i]-(d[i+1] if i+1<m else 0) for i in range(m)]
            check(score(A,d)==sum(g[r]*g[s]*H(A,r+1,s+1) for r in range(m) for s in range(m)))
            check(score(A,d)<=score(JJ,d))
            if m%2:
                C=[row[:m] for row in A[:m]];B=[[F(0)]*m for _ in range(m)];q=19
                for i in range(m):
                    for j in range(i+1,m): B[i][j]=F(int(C[i][j]*q),q);B[j][i]=-B[i][j]
                w=skew_kernel(B);s=dot(w,w);v=mv(C,w);err=dot(v,v)/s
                check(err<=F(m*m,q*q))
                residual=0
                for i in range(m):
                    u=[F(i==j)-w[i]*w[j]/s for j in range(m)];y=mv(C,u)
                    check(dot(y,y)<=dot(u,u));residual+=dot(y,y)
                check(H(C,m,m)==residual+err);check(H(C,m,m)<=m-1+err)
print('PASS',count,'exact rational assertions; not a Lean kernel test')
