from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(316)
count=0
def ck(v):
    global count
    assert v
    count+=1
def transpose(A):return [list(r) for r in zip(*A)]
def mul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def Jmat(n):
    A=[[F(0) for _ in range(n)] for _ in range(n)]
    for i in range(0,n,2):A[i+1][i]=1;A[i][i+1]=-1
    return A
def weights(b,k,n):
    p=b+2; N=sum(F(1,p**(2*i)) for i in range(k)); C=N*F((p-1)**2,p**2)
    return [N*C/F((p+i-1)*(p+i)) for i in range(n)]
def rect(A,r,s):return sum(A[j][i]**2 for i in range(r) for j in range(s))
def score(A,d,m):return sum(d[i]*d[j]*A[j][i]**2 for i in range(m) for j in range(m))/2
for n in (2,4,6,8,10,12):
    J=Jmat(n)
    for b,k in product((0,2,7),(1,3)):
        d=weights(b,k,n)
        for trial in range(7):
            O=eye(n)
            if trial:
                for _ in range(n):
                    i,j=rng.sample(range(n),2);t=F(rng.randint(1,7),rng.randint(2,8));a=(1-t*t)/(1+t*t);z=2*t/(1+t*t)
                    G=eye(n);G[i][i]=G[j][j]=a;G[i][j]=-z;G[j][i]=z;O=mul(G,O)
            A=mul(mul(O,J),transpose(O))
            ck(mul(transpose(A),A)==eye(n))
            for m in range(1,n+1):
                H=rect(A,m,m); ck(H<=m-m%2)
                G=sum((d[i]-d[j])**2*A[j][i]**2 for i in range(m) for j in range(m))
                leak=sum(d[i]**2*(1-sum(A[j][i]**2 for j in range(m))) for i in range(m))
                ck(leak>=0);ck(G+4*score(A,d,m)+2*leak==2*sum(v*v for v in d[:m]))
                if H==m:ck(all(A[j][i]==0 for i in range(m) for j in range(m,n)))
                if not m%2:
                    g=[d[i]-(d[i+1] if i+1<m else 0) for i in range(m)]
                    delta=score(J,d,m)-score(A,d,m)
                    ck(delta==sum(g[r-1]*g[s-1]*(rect(J,r,s)-rect(A,r,s)) for r in range(1,m+1) for s in range(1,m+1))/2)
                    ck(delta>=0)
                    for r in range(2,m+1,2):ck(delta>=g[r-1]**2*(r-rect(A,r,r))/2)
            if n>=4:
                a=d[0]*d[1]+d[2]*d[3];z=d[0]*d[2]-d[1]*d[3];t=z/(2*a);alpha=(1-t*t)/(1+t*t);beta=2*t/(1+t*t)
                ck(alpha**2+beta**2==1);ck(alpha*a+beta*z>a)
for signs in product((-1,1),repeat=3):ck((signs[0]==1 and signs[1]==1 and -signs[2]==1)==(signs==(1,1,-1)))
print('PASS exact assertions:',count)
