"""Independent exact finite models; not a Lean execution or universal proof."""
from fractions import Fraction as F
from itertools import product
from random import Random
from collections import Counter
rng=Random(89); checks=Counter()
def ck(name,x):
    assert x,name
    checks[name]+=1
def dot(a,b):return sum((x*y for x,y in zip(a,b)),F(0))
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def mul(c,a):return [c*x for x in a]
def words(q,n):return [w for k in range(n+1) for w in product(range(q),repeat=k)]
def solve(G,j):
    A=[list(map(F,r))+[F(x)] for r,x in zip(G,j)];n=len(A)
    for i in range(n):
        k=next(k for k in range(i,n) if A[k][i]);A[k],A[i]=A[i],A[k];p=A[i][i];A[i]=[x/p for x in A[i]]
        for k in range(n):
            if k!=i:
                c=A[k][i];A[k]=sub(A[k],mul(c,A[i]))
    return [r[-1] for r in A]
def normals(edges,q,n):
    return [[F(-1 if e==w else 1 if len(e)==len(w)+1 and e[:-1]==w and e[-1]<q else 0) for e in edges] for w in words(q,n)]
def proj(N,x):
    G=[[dot(a,b) for b in N] for a in N];a=solve(G,[dot(v,x) for v in N]);return [dot(a,col) for col in zip(*N)]
for q,K in [(2,3),(3,2),(4,2)]:
    edges=words(q+1,K);inside=[all(i<q for i in e) for e in edges];N=normals(edges,q,K-1);small=normals(edges,q,0);C=[F(-1 if not e else 0) for e in edges];L=proj(N,C);R=sub(C,L);k=dot(R,R)
    for j in range(12):
        X=[F(rng.randrange(-7,8),rng.randrange(1,9)) for e in edges];Y=[F(rng.randrange(-7,8),rng.randrange(1,9)) for e in edges];M=[x if s else F(0) for x,s in zip(X,inside)];My=[x if s else F(0) for x,s in zip(Y,inside)];W=proj(N,X);Wy=proj(N,Y);B=mul(dot(X,R)/k,R);P=sub(sub(M,W),B);Z=sub(X,M)
        ck('mask',dot(M,Y)==dot(X,My));ck('mask',dot(M,Z)==0);ck('mask',dot(M,M)<=dot(X,X));ck('mask',all(not x or s for x,s in zip(W,inside)))
        ck('projection',W==proj(N,M));ck('projection',W==proj(N,W));ck('projection',dot(W,Y)==dot(X,Wy));ck('projection',dot(W,W)<=dot(X,X));ck('projection',proj(N,add(X,Y))==add(W,Wy));ck('projection',proj(N,mul(F(2,7),X))==mul(F(2,7),W));ck('projection',all(dot(sub(X,W),v)==0 for v in N));ck('projection',proj(small,W)==proj(small,X));ck('projection',dot(W,W)==dot(proj(small,X),proj(small,X))+dot(sub(W,proj(small,X)),sub(W,proj(small,X))))
        ck('decomposition',add(add(add(Z,W),B),P)==X);ck('decomposition',all(dot(a,b)==0 for i,a in enumerate([Z,W,B,P]) for b in [Z,W,B,P][i+1:]));ck('decomposition',dot(X,X)==sum(dot(a,a) for a in [Z,W,B,P]));ck('decomposition',dot(B,R)==dot(X,R));ck('decomposition',proj(N,P)==[0]*len(edges));ck('decomposition',dot(P,R)==0)
# Actual infinite model: sibling frontier values +1,-1; extend each uniformly.
# X=U-(q-1)T has no flow pairing, is the combination -q*sum a_v L_v.
for q in range(2,8):
    for N in range(5):
        EU=F(2);ET=EU/(q-1);EX=EU+(q-1)**2*ET;EZ=(q-1)**2*ET
        # sharp ratio uses nonzero U and X tail coefficient - (q-1) times T
        ck('sharp-model',EX/EZ==F(q,q-1));ck('sharp-model',EU==(q-1)*ET)
        for K in range(N+1,N+7):
            tail=sum((F(1,q**m) for m in range(1,K-N+1)),F(0));ck('sharp-model',tail+F(1,q**(K-N)*(q-1))==F(1,q-1))
# Spectral finite sums and remainders, without analytical continuation.
for q in range(2,9):
    for s in range(2,8):
        r=F(1,q**(s-1));z=F(1,(q-1)**(s-1))/(1-r)
        ck('spectral-zeta',z*(q-1)**(s-1)==1/(1-r))
        for n in range(10):
            part=sum((F(1,((q-1)*q**j)**(s-1)) for j in range(n)),F(0));ck('spectral-zeta',z-part==z*r**n);ck('spectral-zeta',0<=z-part<=F(2,q**n))
        for k in range(8):ck('spectral-zeta',z*r**(k+1)<=F(1,2**k))
# Arithmetic product distinction: unique powers of primes vs ordered words.
for t in range(2,7):
    for K in range(1,6):
        fact=product(range(K+1),repeat=2);vs=[2**i*3**j for i,j in fact];ck('multiplicative',len(vs)==len(set(vs)));ck('multiplicative',sum(F(1,x**t) for x in vs)==sum(F(1,2**(i*t)) for i in range(K+1))*sum(F(1,3**(j*t)) for j in range(K+1)))
    ck('multiplicative',F(1,6**t)+F(1,6**t)!=F(1,6**t))
# shell telescoping: inverse-square tail and kappa finite correction
for p in range(1,12):
    for n in range(1,12):
        invsq=sum((F(1,m*m) for m in range(p+1,p+n+1)),F(0));kap=sum((F(m-1,2*m*(m+1)**2) for m in range(p,p+n)),F(0));ck('shell',kap==invsq-F(1,2*p)+F(1,2*(p+n)))
for k,v in sorted(checks.items()):print(k,v)
print('PASS',sum(checks.values()))
