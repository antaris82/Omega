from fractions import Fraction as F
from itertools import product
from collections import Counter
from R183_FINITE_SECTOR_MODEL import basis, projector, mul, transpose
C=Counter()
def ck(x,k):
    assert x,k
    C[k]+=1
def ident(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def refl(P):return [[2*x-int(i==j) for j,x in enumerate(r)] for i,r in enumerate(P)]
def pre(a,b):return next((i for i,(u,v) in enumerate(zip(a,b)) if u!=v),len(a))
for q,N in [(2,2),(3,2),(4,2),(3,3)]:
    E=[w for d in range(1,N+1) for w in product(range(q),repeat=d)]
    # All homogeneous cones at each node, with initial alphabet b.
    A=[(v,b) for d in range(N) for v in product(range(q),repeat=d) for b in range(2,q+1)]
    P={a:projector(basis(E,*a,N)) for a in A}
    for a in A:
        v,b=a
        S={i for i,e in enumerate(E) if len(e)>len(v) and e[:len(v)]==v and all(c<b for c in e[len(v):])}
        ch=[]; co=[]
        for d in A:
            u,c=d
            T={i for i,e in enumerate(E) if len(e)>len(u) and e[:len(u)]==u and all(j<c for j in e[len(u):])}
            if T<=S:
                ck(mul(P[a],P[d])==P[d],'nested');ch.append(d)
            if not S&T:
                ck(all(P[d][i][j]==0 for i in S for j in range(len(E))),'complement_zero');co.append(d)
        i,j=E.index(v+(0,)),E.index(v+(1,))
        ck(P[a][i][j]!=0,'duality_witness')
        for d in ch[:3]:
            U=mul(refl(P[a]),refl(P[d]))
            ck(mul(transpose(U),U)==ident(len(E)),'isometry')
            ck(mul(P[a],U)==mul(U,P[a]),'parent_conservation')
            ck(all(U[i]==ident(len(E))[i] for i in range(len(E)) if i not in S),'omitted_fixed')
            for z in co[:2]:ck(mul(U,P[z])==mul(P[z],U),'locality')
for q,N in [(2,1),(2,2),(2,4),(3,2),(3,3),(4,2),(5,2)]:
    X=list(product(range(q),repeat=N));m=len(X);mu=F(1,m)
    def J(a,b):return F(0) if a==b else F(q-1,q+1)*(q**(2*pre(a,b)+1)+1)
    K=[[J(a,b) for b in X] for a in X]
    def E(k,i,j):return F(q**k,m) if X[i][:k]==X[j][:k] else F(0)
    for i in range(m):
        for j in range(m):
            l=mu*(sum(K[i]) if i==j else -K[i][j])
            h=sum((F((q-1)*q**k)*(E(k+1,i,j)-E(k,i,j)) for k in range(N)),F(0))
            ck(l==h,'jump_vs_haar')
    for d in range(1,N+1):
        f=[int(a[:d]==X[0][:d]) for a in X]
        G=[mu/2*sum(K[i][j]*(f[i]-f[j])**2 for i in range(m)) for j in range(m)]
        ck(max(G)==F(q-1,2*(q+1))*(q**d-F(1,q**d)),'indicator_gamma')
    for s in range(4):
        f=[F((i*i+3*s*i+1)%11-5) for i in range(m)]
        g=[F((i+2*s)%7-3) for i in range(m)]
        G=max(mu/2*sum(K[i][j]*(f[i]-f[j])**2 for i in range(m)) for j in range(m))
        for i,a in enumerate(X):
            for j,b in enumerate(X):
                ck(f[i]*g[i]-f[j]*g[j]-f[i]*(g[i]-g[j])==(f[i]-f[j])*g[j],'gradient_commutator')
                if i!=j:ck((f[i]-f[j])**2<=G*8*q**pre(a,b)/K[i][j],'metric_upper')
        ck(sum(mu*f[i]*mu*sum(K[i][j]*(f[i]-f[j]) for j in range(m)) for i in range(m))==mu*mu/2*sum(K[i][j]*(f[i]-f[j])**2 for i in range(m) for j in range(m)),'gradient_energy')
    for k in range(N):
        lam=(q-1)*q**k
        for t in [F(0),F(1,10),F(1),F(3)]:
            r=1/(1+t*lam)
            ck(0<r<=1 and (1+t*lam)*r==1,'implicit_step')
            if t*lam>2:ck(abs(1-t*lam)>1,'explicit_instability')
print('R186 exact model PASS',sum(C.values()),dict(C))
