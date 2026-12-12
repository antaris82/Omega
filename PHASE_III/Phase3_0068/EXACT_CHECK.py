import sympy as S
from itertools import product
import random
checks=0
def ck(v):
    global checks
    assert v
    checks+=1
def refl(v):
    return 2*v*v.T/(v.dot(v))-S.eye(v.rows)
def transport(a,b):
    return refl(b)*refl(a+b)
# Marked normals: fixed incoming edge and nested outgoing sets.
for m in range(1,9):
 for n in range(m,13):
    I=S.eye(n+1); e=I[:,0]
    C=sum((I[:,i] for i in range(1,m+1)),S.zeros(n+1,1))
    D=sum((I[:,i] for i in range(1,n+1)),S.zeros(n+1,1))
    N=C-e; M=D-e
    ck(C.dot(D)==m);ck(N.dot(M)==m+1);ck(C.dot(e)==0)
    # Squared normalized overlap; compare exact squared norm without irrational arithmetic.
    ck(S.Rational(C.dot(D)**2,C.dot(C)*D.dot(D))==S.Rational(m,n))
    ck(S.Rational(N.dot(M)**2,N.dot(N)*M.dot(M))==S.Rational(m+1,n+1))
    # raw skew commutator on incoming direction shrinks.
    Q=N*N.T/(m+1); R=e*e.T
    K=Q*R-R*Q
    ck(K*e==-C/(m+1));ck((K*e).dot(K*e)==S.Rational(m,(m+1)**2))
# Complete finite mark triangle: total normal support sizes 4,9,16.
for x,y,z in [(2,3,4),(2,4,5),(3,4,5),(1,2,3)]:
    d=z*z; I=S.eye(d);e=I[:,0]
    ns=[(-e+sum((I[:,i] for i in range(1,k*k)),S.zeros(d,1)))/k for k in (x,y,z)]
    a,b,c=ns
    ck(a.dot(a)==b.dot(b)==c.dot(c)==1)
    U,V,W=transport(a,b),transport(b,c),transport(c,a)
    for X,u,v in [(U,a,b),(V,b,c),(W,c,a)]:
        ck(X.T*X==I);ck(X*u==v);ck(transport(v,u)==X.T)
        ck(X.T*v==u)
    H=W*V*U;ck(H*a==a);ck(H.T*H==I);ck(H!=I)
    ab,bc,ac=a.dot(b),b.dot(c),a.dot(c)
    gram=S.Matrix([[1,ab,ac],[ab,1,bc],[ac,bc,1]])
    tau2=gram.det()/(1+ab+bc+ac)**2
    cos=(1-tau2)/(1+tau2)
    ck(S.trace(H)==d-2+2*cos)
    if (x,y,z)==(2,3,4):ck(cos==S.Rational(17,18));ck(S.trace(H)==S.Rational(143,9))
# Finite depth test for the depth averaging isometry. Rescaled coordinates
# use rational diagonal Gram b^{-depth}; truncation is NOT an infinite isometry.
for b,L in [(1,6),(2,4),(3,3),(4,2)]:
    words=[w for n in range(L+1) for w in product(range(b),repeat=n)]
    ix={w:i for i,w in enumerate(words)};N=len(words);I=S.eye(N)
    G=S.diag(*[S.Rational(1,b**len(w)) for w in words]);Gi=G.inv()
    T=S.zeros(N)
    for w in words:
        if len(w)<L:
            for i in range(b):T[ix[w+(i,)],ix[w]]=1
    B=Gi*T.T*G
    ck(B*T==S.diag(*[int(len(w)<L) for w in words]))
    P=[T**n*B**n for n in range(L+2)];D=I-P[1]
    F=[P[n]-P[n+1] for n in range(L+1)]
    ck(sum(F,S.zeros(N))==I)
    for n,f in enumerate(F):
        ck(f==T**n*D*B**n);ck(f*f==f);ck(Gi*f.T*G==f)
        for j,g in enumerate(F):
            if n!=j:ck(f*g==S.zeros(N))
        for w in words:
            if len(w)>=n:ck(P[n][ix[w],ix[w]]==S.Rational(1,b**n))
    A=sum((T*F[n] for n in range(0,L+1,2)),S.zeros(N));Astar=Gi*A.T*G
    J=Astar-A;S0=A+Astar;H=Astar*A-A*Astar;Pi=Astar*A+A*Astar
    ck(A*A==S.zeros(N));ck(Pi*Pi==Pi);ck(J*J==-Pi);ck(S0*S0==Pi);ck(H*H==Pi)
    ck(H*S0==J);ck(S0*H==-J);ck(Gi*J.T*G==-J)
    # Simultaneously permute every child alphabet, preserving orientation.
    R=S.zeros(N)
    for w in words:R[ix[tuple((i+1)%b for i in w)],ix[w]]=1
    ck(R*T==T*R);ck(R*J==J*R);ck(R*Pi==Pi*R)
# Independent finite terminal Schur complement, Green pin and moments.
rng=random.Random(68)
for n in range(4,11):
 for trial in range(5):
    L=S.zeros(n)
    for i in range(1,n):
        e=S.eye(n)[:,i]-S.eye(n)[:,rng.randrange(i)]; L+=e*e.T
    a=0;r=1;X=list(range(2,n));rng.shuffle(X);X=X[:rng.randrange(1,len(X)+1)]
    def dtn(B):
        I=[i for i in range(n) if i not in B]
        return L.extract(B,B)-L.extract(B,I)*L.extract(I,I).inv()*L.extract(I,B) if I else L.extract(B,B)
    G=L.extract(list(range(1,n)),list(range(1,n))).inv()
    ids=[x-1 for x in X];M=G.extract(ids,ids);u=G.extract(ids,[0]);delta=1/G[0,0]
    N=M-delta*u*u.T
    F=dtn([a]+X);P=dtn([a,r]+X)
    ck(M==F[1:,1:].inv());ck(N==P[2:,2:].inv())
    for k in range(1,5):
        ck(S.trace(M**k)-S.trace(N**k)==delta*sum((u.T*N**j*M**(k-1-j)*u)[0] for j in range(k)))
print(f'PASS {checks} exact assertions')
