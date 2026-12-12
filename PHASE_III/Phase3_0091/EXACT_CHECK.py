from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
import sys
assert __debug__
rng=Random(3091); counts=Counter()
def ck(k,x):
 assert x,k
 counts[k]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def v():return F(rng.randrange(-11,12),rng.randrange(1,8))
for d in range(1,15):
 for _ in range(30):
  x=[v() for i in range(d)];y=[v() for i in range(d)];cut=[rng.randrange(2) for i in x];px=[a*c for a,c in zip(x,cut)];py=[a*c for a,c in zip(y,cut)];rx=[a-b for a,b in zip(x,px)];ry=[a-b for a,b in zip(y,py)];err=dot(x,y)-dot(px,py)
  ck('pair_identity',err==dot(rx,ry));ck('pair_bound',err**2<=dot(rx,rx)*dot(ry,ry));ck('certificate',not(dot(px,py)**2>dot(rx,rx)*dot(ry,ry)) or dot(x,y)!=0)
# finite product probability weights, independent nested averaging
for q in range(1,6):
 for n in range(5):
  words=list(product(range(q),repeat=n));x={w:v() for w in words};y={w:v() for w in words}
  def avg(n,f):return f(()) if n==0 else sum(avg(n-1,lambda w,c=c:f((c,)+w)) for c in range(q))/q
  f=lambda w:x[w]*y[w];p=sum(map(f,words))/q**n
  ck('cylinder_integral',avg(n,f)==p);ck('cylinder_refinement',avg(n+1,lambda w:f(w[1:]))==p);ck('cylinder_mass',avg(n,lambda _:F(1))==1)
# independent prefix-kernel matrix. Chronological words; Lean uses reversed list.
def matrix(q,n):
 W=list(product(range(q),repeat=n));m=len(W);A=[[F(0) for _ in W] for _ in W]
 for i,x in enumerate(W):
  for j,y in enumerate(W):
   if i==j:continue
   k=next(k for k in range(n) if x[k]!=y[k]);J=F((q-1)*(q*q**(2*k)+1),q+1)/m;A[i][j]=-J;A[i][i]+=J
 return W,A
def mv(A,x):return [dot(r,x) for r in A]
def inverse(A):
 n=len(A);B=[r[:]+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
 for j in range(n):
  k=next(i for i in range(j,n) if B[i][j]);B[j],B[k]=B[k],B[j];z=B[j][j];B[j]=[x/z for x in B[j]]
  for i in range(n):
   if i!=j:
    z=B[i][j];B[i]=[x-z*y for x,y in zip(B[i],B[j])]
 return [r[n:] for r in B]
for q in range(2,6):
 for n in range(1,4):
  W,A=matrix(q,n);m=len(W);modes=[]
  ck('kernel_constant',mv(A,[F(1)]*m)==[0]*m)
  for k in range(n):
   lam=(q-1)*q**k
   for u in product(range(q),repeat=k):
    for c in range(1,q):
     x=[F((w[k]==c)-(w[k]==0)) if w[:k]==u else F(0) for w in W];modes.append(x);ck('kernel_eigenmode',mv(A,x)==[lam*a for a in x])
  ck('mode_count',len(modes)==m-1)
  for N in range(n+1):
   x=[v() for w in W];z={u:sum(x[i] for i,w in enumerate(W) if w[:N]==u)/q**(n-N) for u in product(range(q),repeat=N)};r=[a-z[w[:N]] for a,w in zip(x,W)];ck('spectral_cut',(q-1)*q**N*dot(r,r)<=dot(x,mv(A,x)))
   if N<n:
    h=next(x for x in modes if mv(A,x)==[(q-1)*q**N*a for a in x]);ck('sharp_cut',(q-1)*q**N*dot(h,h)==dot(h,mv(A,h)))
  if m<=32:
   B=inverse([[a+F(1,m) for a in row] for row in A]);C=[[a-F(1,m) for a in row] for row in B]
   ck('trace_inverse',sum(C[i][i] for i in range(m))==n);ck('trace_square',sum(C[i][j]*C[j][i] for i in range(m) for j in range(m))==F(q,(q-1)**2)*(1-F(1,q**n)))
   for i in range(m):ck('inverse_on_mean_zero',mv(A,[C[j][i] for j in range(m)])==[F(j==i)-F(1,m) for j in range(m)])
# independent enumeration of actual common edge paths
for q in range(2,5):
 for r in range(2,5):
  for k in range(min(q,r)+1):
   A=tuple(range(q));B=tuple(range(k))+tuple(range(q,q+r-k));total=F(1,q*r)+F((q-1)*(r-1)*k,q*r*(q*r-k))
   for N in range(5):
    x={():-F(1,q)};y={():-F(1,r)}
    for n in range(1,N+1):
     x.update({w:F(q-1,q**(n+1)) for w in product(A,repeat=n)});y.update({w:F(r-1,r**(n+1)) for w in product(B,repeat=n)})
    p=sum(x[w]*y[w] for w in x.keys()&y.keys());tail=F((q-1)*(r-1)*k,q*r*(q*r-k))*F(k,q*r)**N
    ck('radial_exact_tail',p+tail==total);ck('radial_positivity',total>0)
   if k==q:ck('radial_nested',total==F(1,r))
# finite support, including root parent and all edges to zero outside support
for q in range(2,6):
 for n in range(4):
  W=[w for k in range(n+1) for w in product(range(q),repeat=k)]
  for _ in range(10):
   u={w:v() for w in W};mass=sum(a*a for a in u.values());E=u[()]**2+sum((u[w]-u.get(w+(c,),0))**2 for w in W for c in range(q));cross=sum(u[w]*u.get(w+(c,),0) for w in W for c in range(q));ck('potential_degree',E==(q+1)*mass-2*cross);ck('potential_bound',6*E>=(2*q-3)*mass)
# counterexample: disjoint subspaces need not orthogonal, missing boundary invalidates coercivity
ck('counterexample_trivial_intersection',dot([1,0],[1,1])!=0)
ck('counterexample_missing_boundary',6*0<3)
for k,c in sorted(counts.items()):print(k,c,'PASS')
print('TOTAL',sum(counts.values()),'PASS (finite exact rational model; not Lean)')
