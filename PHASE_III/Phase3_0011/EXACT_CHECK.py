from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(311)
count=0

def ck(v):
    global count
    assert v, count
    count+=1

def add(x,y): return [a+b for a,b in zip(x,y)]
def neg(x): return [-a for a in x]
def sub(x,y): return add(x,neg(y))
def scale(a,x): return [a*v for v in x]
def unit(n,i): return [Q(j==i) for j in range(n)]

# Exact rational weighted-coordinate model of the actual finite prefix plus U-residual.
# Two extra directions realize the 0 and 1 spectral endpoints of P Q P.
for p in range(2,10):
 for depth in range(1,6):
  N=sum(Q(1,p**(2*k)) for k in range(depth))
  A=(1-Q(1,p**(2*depth)))/(p+1)
  C=A*(p-1)
  m=7; dim=m+3
  lam=[A*(1-Q(p-1,p+i-1)) for i in range(m+1)]
  ds=[N*(lam[i+1]-lam[i]) for i in range(m)]
  W=ds+[N-sum(ds),Q(1),Q(1)]
  U=[Q(1)]*(m+1)+[Q(0),Q(0)]
  E=lambda x,y:sum(w*a*b for w,a,b in zip(W,x,y))
  def P(x): return add(scale(E(U,x)/N,U),add(scale(x[m+1],unit(dim,m+1)),scale(x[m+2],unit(dim,m+2))))
  def q(k,x): return [v if i<k or i==m+1 else Q(0) for i,v in enumerate(x)]
  def F(i,x): return sub(q(i+1,x),q(i,x))
  def B(x):
      ax=P(q(1,P(x))); aa=P(q(1,P(ax)))
      return scale(1/(lam[1]*(1-lam[1])),sub(ax,aa))
  ck(E(U,U)==N);ck(all(v>0 for v in W));ck(lam[0]==0)
  for i in range(m):
   di=unit(dim,i);ck(F(i,U)==di);ck(P(di)==scale(lam[i+1]-lam[i],U))
  for x in [unit(dim,i) for i in range(dim)]+[[Q(rng.randint(-8,8),rng.randint(1,8)) for _ in W] for _ in range(3)]:
   ck(B(x)==scale(E(U,x)/N,U));ck(B(B(x))==B(x));ck(P(P(x))==P(x))
   for i,j in product(range(m),repeat=2):
    di,dj=unit(dim,i),unit(dim,j)
    t=F(j,P(F(i,x)))
    ck(t==scale(x[i]*(lam[i+1]-lam[i]),dj))
    ck(scale(1/(lam[i+1]-lam[i]),t)==scale(x[i],dj))
    global_unscaled=F(j,B(F(i,x)))
    ck(scale(N,global_unscaled)==scale(E(di,x),dj))
    ck(ds[i]*ds[j]/(N*N)>0)
    # Squared normalized coefficient, since actual square roots need not be rational.
    ck((lam[i+1]-lam[i])**2*ds[j]/ds[i]==ds[i]*ds[j]/(N*N))
  ck(E(U,U)-sum(ds)>0)
  ck(E(U,U)*(1-A)>0)

# Independent Euclidean normalized matrix model; tests matrix units, skew brackets,
# finite J, the complement, finite orthogonal rotations.
for dim in (4,6,8):
 for x in [unit(dim,i) for i in range(dim)]+[[Q(rng.randint(-9,9),rng.randint(1,9)) for _ in range(dim)] for _ in range(6)]:
  def M(j,i,v): return scale(v[i],unit(dim,j))
  def S(j,i,v): return sub(M(j,i,v),M(i,j,v))
  for i,j,k in product(range(dim),repeat=3):
   ck(M(k,j,M(j,i,x))==M(k,i,x))
   if i!=j and i!=k:
    ck(sub(S(j,i,S(k,i,x)),S(k,i,S(j,i,x)))==S(k,j,x))
  for i,j,k,l in product(range(min(dim,4)),repeat=4):
   ck(M(k,l,M(j,i,x))==(M(k,i,x) if l==j else [Q(0)]*dim))
  jv=[Q(0)]*dim
  for n in range(dim//2):
   jv=add(jv,S(2*n+1,2*n,x))
   expect=[v for a,b in zip(x[::2],x[1::2]) for v in (-b,a)]
   ck(jv==expect[:2*n+2]+[Q(0)]*(dim-2*n-2))
  for i,j in product(range(dim),repeat=2):
   if i==j: continue
   a,t=Q(3,5),Q(4,5)
   z=add(x,add(scale(a-1,add(M(i,i,x),M(j,j,x))),scale(t,S(j,i,x))))
   ck(sum(v*v for v in z)==sum(v*v for v in x))
  for a in (Q(-3,2),Q(0),Q(5,3)):
   ck(sum(v*v for v in sub(unit(dim,1),scale(a,unit(dim,0))))==1+a*a)
print('PASS',count,'exact rational assertions; weighted finite model and independent Euclidean model; not Lean')
