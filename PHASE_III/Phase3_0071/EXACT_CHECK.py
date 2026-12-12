"""Finite exact checks for mathematical identities; not a kernel or infinite-limit test."""
from fractions import Fraction as F
import random
import sympy as s
count=0
def check(x):
    global count
    assert x
    count+=1
# Rational radial Green function, root source, finite ball with full exterior grounding.
for b in range(2,13):
    c=F(b,b*b-1)
    g=lambda d:c*F(1,b)**d
    check((b+1)*(g(0)-g(1))==1)
    check(2*(g(0)-g(1))==F(2,b+1))
    for d in range(1,21):
        check((b+1)*g(d)==g(d-1)+b*g(d+1))
        check(0<2*(g(0)-g(d))<=d)
    for R in range(1,9):
        # independent backward elimination on the radial recurrence, g(R+1)=0
        slope=F(0)
        for _ in range(R): slope=1/(b+1-b*slope)
        root=1/((b+1)*(1-slope))
        check(root==c*(1-F(1,b)**(R+1)))
# Actual finite ball incidence matrices, full boundary stubs, direct inversion.
for b in range(2,5):
    parents=[-1]; lev=[0]
    for i in range(1+b+1):
        if i>=len(parents): break
        if lev[i]>=2: continue
        for _ in range(b+1 if i==0 else b): parents.append(i);lev.append(lev[i]+1)
    n=len(parents);edges=[(p,i) for i,p in enumerate(parents) if p!=-1]
    for i in range(n):
        if lev[i]==2: edges.extend([(i,-1)]*b)
    B=s.zeros(len(edges),n)
    for k,(i,j) in enumerate(edges):
        B[k,i]=1
        if j!=-1:B[k,j]=-1
    L=B.T*B;G=L.inv();P=B*G*B.T
    check(P*P==P);check(P.T==P);check(all(L[i,i]==b+1 for i in range(n)))
    check(G[0,0]==s.Rational(b,b*b-1)*(1-s.Rational(1,b)**3))
    for i in range(1,n):
        R=G[0,0]+G[i,i]-2*G[0,i]
        check(R>0);check(R<=2*s.Rational(b,b*b-1)*(1-s.Rational(1,b)**lev[i]))
    check(P[0,0]==G[0,0]+G[1,1]-2*G[0,1])
# Galerkin source minimization on marked tree incidence and unrelated vector families.
rng=random.Random(71)
for n in range(2,9):
    for k in range(5):
        B=s.zeros(n+1,n)
        for i in range(n):
            B[i,i]=1
            if i:B[i,rng.randrange(i)]=-1
        B[n,n-1]=1
        x=s.Matrix([rng.randrange(-5,6) for _ in range(n+1)])
        a=(B.T*B).inv()*B.T*x;y=B*a
        check(B.T*(x-y)==s.zeros(n,1));check(y.dot(x-y)==0)
        check(x.dot(x)==y.dot(y)+(x-y).dot(x-y))
        check(y.dot(y)<=x.dot(x))
# Infinite scalar Wold formulae tested by exact geometric-series tails, not naive finite-shift truncations.
for r in [F(0),F(1,5),F(1,3),F(1,2),F(2,3),F(3,4)]:
    for N in range(1,15):
        h=[r**j for j in range(N)]
        check(sum(v*v for v in h)*(1-r*r)==1-r**(2*N))
        # inner function coefficients U_r=-r+(1-r^2)sum_{k>=1} r^{k-1} z^k
        u=[-r]+[(1-r*r)*r**(j-1) for j in range(1,N+1)]
        tail=(1-r*r)*r**(2*N)
        check(sum(v*v for v in u)+tail==1)
        for k in range(1,N+1):
            # exact tail correlation of u with its k-shift
            corr=sum(u[j]*u[j-k] for j in range(k,N+1))
            corr_tail=(1-r*r)*r**(2*N-k)
            check(corr+corr_tail==0)
        # h's companion is orthogonal in the infinite series.
        check(-r+(1-r*r)*sum(r**(2*j+1) for j in range(N))+r**(2*N+1)==0)
# General finite energy Gram equality for T-rI and I-rT, using an isometry to larger carrier.
for n in range(2,9):
    T=s.zeros(n+1,n);I=s.zeros(n+1,n)
    for i in range(n):T[i+1,i]=1;I[i,i]=1
    for r in [s.Rational(0),s.Rational(1,3),s.Rational(2,3),s.Rational(-1,2)]:
        A=T-r*I;C=I-r*T
        check(A.T*A==C.T*C)
print('PASS',count,'exact finite assertions (radial Green, finite wired ball, Galerkin, harmonic and Blaschke coefficients)')
