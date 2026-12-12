from fractions import Fraction as F
from itertools import combinations
n=0
def check(x):
    global n
    assert x
    n+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
for q in range(1,11):
    for m in range(1,25):
        normals=[[-1]+[int(j*q<=i<(j+1)*q) for i in range(q*m)] for j in range(m)]
        e=[-1]+[0]*(q*m)
        s=F(1,q+m)
        u=[s*sum(col) for col in zip(*normals)]
        err=[a-b for a,b in zip(e,u)]
        for i,A in enumerate(normals):
            check(dot(A,err)==0)
            for j,B in enumerate(normals):check(dot(A,B)==(q+1 if i==j else 1))
        check(dot(err,err)==F(q,q+m));check(dot(u,u)==F(m,q+m));check(dot(err,err)<F(q,m))
        w=[F(1)]+[F(1,q)]*(q*m)
        check(dot(w,e)==-1)
        for A in normals:check(dot(w,A)==0)
    for k in range(12):
        m=q*2**k
        check(F(q,q+m)<=F(1,2**k))
for q in range(1,7):
    for m in range(q+1,9):
        normals=[[-1]+[int(j in C) for j in range(m)] for C in combinations(range(m),q)]
        u=[-F(m,m+q*q)]+[F(q,m+q*q)]*m
        e=[-1]+[0]*m
        err=[a-b for a,b in zip(e,u)]
        check(dot(err,err)==F(q*q,m+q*q))
        for A in normals:check(dot(A,err)==0)
for q in range(2,10):
    r=F(1,q)
    for H in range(9):
        for K in range(H,13):
            def v(n,L):return r**(n+1) if n<=L else 0
            d=sum(q**(n+1)*(v(n,H)-v(n+1,H)-v(n,K)+v(n+1,K))**2 for n in range(K+1))
            check(d==(0 if H==K else r**(H+2)+r**(K+2)))
            check(d<=F(1,2**(H+1)))
print('PASS',n,'exact rational assertions (fixed-marking fit, separation, precision, radial gradient differences)')
