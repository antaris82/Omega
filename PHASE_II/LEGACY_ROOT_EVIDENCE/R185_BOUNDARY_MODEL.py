"""Independent rational Schur reduction: dipoles, finite-depth spectra, mass incompatibility."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict,Counter
from pathlib import Path
source=Path(__file__).with_name('R181_EXACT_MODEL.py').read_text()
exec(source[:source.index('for q in range(2,11):')])
C=Counter()
def check(t,k):
    assert t,k
    C[k]+=1

def finite_schur(q,N,W):
    A=defaultdict(dict)
    def connect(a,b,g):
        A[a][b]=A[a].get(b,F(0))+g;A[b][a]=A[b].get(a,F(0))+g
    for d in range(1,N+1):
        for w in product(range(q),repeat=d):connect(w,w[:-1],F(1))
    for d in reversed(range(N)):
        for w in product(range(q),repeat=d):
            nn=list(A[w].items());s=sum(g for _,g in nn)
            for i,(a,g) in enumerate(nn):
                for b,k in nn[i+1:]:connect(a,b,g*k/s)
            for a,_ in nn:del A[a][w]
            del A[w]
    return laplacian([[A[a].get(b,F(0)) for b in W] for a in W])
for q,N in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,1),(4,2),(5,2),(6,1)]:
    W=list(product(range(q),repeat=N));M=len(W)
    S=primitive_response(q,N,W);T=finite_schur(q,N,W)
    def G(a,b):return F(N) if a==b else F(pref(a,b))-F(1,q-1)
    for i,a in enumerate(W):
        for j,b in enumerate(W):
            if i==j:continue
            u=[G(a,w)-G(b,w) for w in W]
            Su=[sum(x*y for x,y in zip(row,u)) for row in S]
            check(Su==[F((l==i)-(l==j)) for l in range(M)],'dipole_primitive_Riesz')
            R=F(2*(N-pref(a,b)))+F(2,q-1)
            check(u[i]-u[j]==R,'dipole_drop')
            check(sum(x*y for x,y in zip(u,Su))==R,'dipole_energy')
            for k in range(M):
                f=u.copy();f[k]+=F(3,2)
                Sf=[x+F(3,2)*row[k] for x,row in zip(Su,S)]
                obj=2*(f[i]-f[j])-sum(x*y for x,y in zip(f,Sf))
                check(obj<=R and R-obj==F(9,4)*S[k][k],'dipole_variation_gap')
    for k in range(N):
        d=N-k
        rate=F((q-1)*q**k)/(1-F(1,q**d))
        check(rate==F(q**(k+1))/sum(F(1,q**r) for r in range(d)),'finite_rate_series')
        for w in product(range(q),repeat=k):
            for j in range(1,q):
                u=[F(0) if x[:k]!=w else F(1) if x[k]<j else F(-j) if x[k]==j else F(0) for x in W]
                check([M*sum(x*y for x,y in zip(row,u)) for row in T]==[rate*x for x in u],'finite_rate_primitive_Schur')
    check(max(F((q-1)*q**k)/(1-F(1,q**(N-k)))/((q-1)*q**k)-1 for k in range(N))==F(1,q-1),'nonuniform_relative_depth_error')
for q in range(2,8):
    for r in range(q+1,10):
        for n in range(1,8):
            m=F(q**n,r**n)
            check(r*m==q*F(q**(n-1),r**(n-1)) and 0<m<1,'subalphabet_mass')
            check(F(1,q**n)!=F(1,r**n),'common_prefix_metric')
print('R185 BOUNDARY MODEL PASS',sum(C.values()),dict(C))
