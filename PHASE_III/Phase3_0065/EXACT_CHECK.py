import sympy as S
from itertools import product
import random
r=random.Random(65); checks=0
def check(p):
    global checks
    assert p
    checks+=1
for m,n in product(range(2,7),repeat=2):
    a=S.Matrix([1]+[1]*(m-1)+[0]*(n-1)); b=S.Matrix([-1]+[0]*(m-1)+[1]*(n-1)); e=S.eye(m+n-1)[:,0]
    I=S.eye(m+n-1); Q=a*a.T/m; R=b*b.T/n
    Fv=S.diag(*([1]*m+[0]*(n-1))); gamma=S.Rational(1,m*n)
    W=a.row_join(b); Pi=W*(W.T*W).inv()*W.T
    check((a.T*b)[0]==-1); check(Q*R*Q==gamma*Q); check(R*Q*R==gamma*R)
    check(Fv*R*Fv==e*e.T/n); check(Fv*(I-R)*Fv==Fv-e*e.T/n)
    D=Q-R; B=Q+R-Pi; K=Q*R-R*Q
    check(D*D==(1-gamma)*Pi); check(B*B==gamma*Pi); check(D*B==K); check(B*D==-K); check(K*K==-gamma*(1-gamma)*Pi); check(K!=S.zeros(m+n-1))
    b1=(I-Q)*b; R1=b1*b1.T/(b1.T*b1)[0]; a1=(I-R)*a; Q1=a1*a1.T/(a1.T*a1)[0]
    check((I-R1)*(I-Q)==I-Pi); check((I-Q1)*(I-R)==I-Pi); check((I-Q)*(I-R)!=(I-R)*(I-Q))
for b in range(1,6):
    for n in range(1,5):
        d=b*n; I=S.eye(d); Fv=S.diag(*([1]*b+[0]*(d-b))); R=S.zeros(d)
        for i in range(b):
            v=S.zeros(d,1); v[i]=-1
            for j in range(n-1):v[b+i*(n-1)+j]=1
            R+=v*v.T/n
        check(R*R==R); check(Fv*(I-R)*Fv==S.Rational(n-1,n)*Fv)
for b in range(1,7):
    N=2*b+1; L=S.zeros(N)
    for i,j in [(0,i) for i in range(1,b+1)]+[(1,i) for i in range(b+1,2*b+1)]:
        L[i,i]+=1; L[j,j]+=1; L[i,j]-=1;L[j,i]-=1
    retained=[i for i in range(N) if i!=1]; H=L.extract(retained,retained)-L.extract(retained,[1])*L.extract([1],retained)/L[1,1]
    check(L[1,1]==b+1)
    for i in range(b+1,2*b+1):check(H[0,retained.index(i)]==-S.Rational(1,b+1))
    keep=list(range(1,b)); internal=list(range(b,len(retained)))
    hh=H.extract([0]+keep,[0]+keep)-H.extract([0]+keep,internal)*H.extract(internal,internal).inv()*H.extract(internal,[0]+keep)
    check(hh[0,0]==b-1)
for n in range(1,6):
    for _ in range(8):
        X=S.Matrix(n,n,lambda i,j:r.randrange(-3,4)); A=X.T*X+S.eye(n); l=S.Matrix([r.randrange(-3,4) for _ in range(n)]); C=S.Rational(r.randrange(1,7),3)
        B=A+C*l*l.T; M=A.inv(); N=B.inv(); u=M*l; d=C/(1+C*(l.T*M*l)[0]);
        check(M-N==d*u*u.T)
        check(S.trace(M*M-N*N)==2*d*(u.T*M*u)[0]-d*d*(u.T*u)[0]**2)
        for s in range(1,5):
            check(S.trace(M**s-N**s)==d*sum((u.T*N**j*M**(s-1-j)*u)[0] for j in range(s)))
print('PASS exact model checks',checks)
