import sympy as S
from fractions import Fraction as Q
import random
nchecks=0
def ck(x):
    global nchecks
    assert x
    nchecks+=1
def outer(a,b): return a*b.T
def wedge(a,b): return outer(a,b)-outer(b,a)
def br(a,b): return a*b-b*a
for m in range(1,7):
 for b in range(1,9):
    # edge coordinates: the first m form retained parent star,
    # edge m-1 is the incoming child edge, next b are child outgoing.
    I=S.eye(m+b); A=I[:,m-1]; C=sum((I[:,i] for i in range(m,m+b)), S.zeros(m+b,1))
    normal=C-A; F=S.diag(*([1]*m+[0]*b)); t=S.Rational(1,b+1)
    Qw=t*outer(normal,normal); P=I-Qw
    ck(Qw*Qw==Qw);ck(P*P==P);ck(F*Qw==-t*outer(A,normal));ck(Qw*F==-t*outer(normal,A))
    K=br(F,P); X=F*P*(I-F)+(I-F)*P*F
    ck(K==t*wedge(A,C));ck(X==t*(outer(A,C)+outer(C,A)))
    V=A.row_join(C); G=V.T*V; Pi=V*G.inv()*V.T
    ck(G==S.diag(1,b));ck(K*K==-b*t*t*Pi);ck(X*X==b*t*t*Pi)
    H=outer(A,A)-outer(C,C)/b
    ck(H*H==Pi);ck(H*X==K);ck(X*H==-K);ck(br(H,K)==2*X);ck(br(X,K)==-2*b*t*t*H)
    R=(2*outer(A,A)-Pi)*(2*(Pi-Qw)-Pi)+(I-Pi)
    ck(R.T*R==I);ck(R==I+2*K-2*t*Pi)
    Ntop=S.zeros(m+b,1)
    for i in range(m):Ntop[i]=1
    T=Ntop.row_join(C); Gt=T.T*T; Pt=T*Gt.inv()*T.T
    M=Pt*P*Pt
    ck((Gt.inv()*T.T*P*T)==S.Matrix([[1-t/m,t*b/m],[t,1-b*t]]))
    ck((M*M==M)==(m==1))
    # boost using rational split generator on unnormalized coordinates
    for u in [Q(1),Q(2),Q(3,2)]:
        # choose rational d with a^2-b*d^2=1 by parametrization
        h=S.Rational(u.numerator,u.denominator)/(b+4)
        aa=(1+b*h*h)/(1-b*h*h);dd=2*h/(1-b*h*h)
        L=I-Pi+aa*Pi+dd*(outer(A,C)+outer(C,A))
        ck(L.T*H*L==H)
for b in range(1,7):
 for k in range(1,7):
    I=S.eye(1+b+k); A=I[:,0]; C=I[:,1]
    B=sum((I[:,i] for i in range(1,1+b)),S.zeros(1+b+k,1))
    D=sum((I[:,i] for i in range(1+b,1+b+k)),S.zeros(1+b+k,1))
    U=A.row_join(B).row_join(C).row_join(D)
    ck(U.rank()==(3 if b==1 else 4))
    ck(B.T*C==S.ones(1,1));ck(B.T*D==S.zeros(1,1));ck(A.T*C==S.zeros(1,1));ck(A.T*D==S.zeros(1,1))
    L=wedge(A,B); M=wedge(C,D); N=br(L,M)
    ck(N==wedge(A,D));ck(br(L,N)==-wedge(B,D));ck(br(M,N)==k*wedge(A,C));ck(br(L,wedge(A,C))==-wedge(B,C))
    gens=[L,M,N,br(L,N),br(M,N),br(L,wedge(A,C))]
    ck(S.Matrix.hstack(*[g.reshape(g.rows*g.cols,1) for g in gens]).rank()==(3 if b==1 else 6))
    # rotations obtained from the two actual local elimination reflections
    P1=outer(A,A)+outer(B,B)/b; P2=outer(C,C)+outer(D,D)/k
    R1=I+2*(L-P1)/(b+1); R2=I+2*(M-P2)/(k+1)
    ck(R1.T*R1==I);ck(R2.T*R2==I)
    diff=(R2*R1-R1*R2)*A
    ck(D.T*diff==S.Matrix([[S.Rational(4*k,(b+1)*(k+1))]]))
    loop=R1*R2*R1.T*R2.T;ck(loop!=I);ck(loop.T*loop==I)
# Grounded prefix Green matrix vs independent Schur complement, also pin one more vertex.
rng=random.Random(67)
for n in range(4,13):
 for rep in range(5):
    par=[None]+[rng.randrange(i) for i in range(1,n)]
    inc=S.zeros(n-1,n-1)
    L=S.zeros(n)
    for i in range(1,n):
        u=S.zeros(n,1);u[i]=1;u[par[i]]=-1;L+=outer(u,u)
        inc[i-1,i-1]=1
        j=par[i]
        while j!=0:inc[i-1,j-1]=1;j=par[j]
    G=inc*inc.T;ck(L[1:,1:].inv()==G)
    pin=rng.randrange(1,n);keep=[i for i in range(1,n) if i!=pin];ix=[i-1 for i in keep]
    Gpin=G.extract(ix,ix)-G.extract(ix,[pin-1])*G.extract([pin-1],ix)/G[pin-1,pin-1]
    ck(Gpin==L.extract(keep,keep).inv())
    X=sorted(rng.sample(keep,max(1,len(keep)//2)));Y=[i for i in keep if i not in X];ix=[i-1 for i in X]
    A=L.extract(X,X)
    if Y:A-=L.extract(X,Y)*L.extract(Y,Y).inv()*L.extract(Y,X)
    ck(A.inv()==G.extract(ix,ix)-G.extract(ix,[pin-1])*G.extract([pin-1],ix)/G[pin-1,pin-1])
for b in range(1,10):
    R=Q(0)
    for n in range(1,12):
        g=1/(1+R); target=Q(1,n) if b==1 else Q(b**(n-1)*(b-1),b**n-1)
        ck(g==target);R=(1+R)/b
print('PASS exact model checks',nchecks)
