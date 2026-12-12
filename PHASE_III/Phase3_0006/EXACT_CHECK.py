from fractions import Fraction as F
from itertools import product
import random
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(a,x): return tuple(a*b for b in x)
def sub(x,y): return add(x,scale(-1,y))
def outer(a,u,x): return sub(scale(dot(u,x),a),scale(dot(a,x),u))
def unit(n,i): return tuple(F(j==i) for j in range(n))
# Actual scalar formulas: no claim to evaluate Lean's infinite Omega carrier.
for p in range(2,7):
 for k in range(1,5):
  N=sum(F(1,p**(2*i)) for i in range(k)); A=N*F(p-1,p*p); C=A*(p-1)
  for n in range(12):
   q=p+n; lam=lambda q: A*(1-F(p-1,q-1)); B=N*C/(q-1)
   inc=N*(lam(q+1)-lam(q));check(inc==N*C/F((q-1)*q)>0)
   check(N*lam(q)+B==N*A)
   check(B*(N-B)>0)
   for h in range(7):
    partial=sum(N*N*F((p-1)**2,p**(i+3)) for i in range(h))
    check(partial+N*N*F(p-1,p**(h+2))==N*A)
  for q in range(p,p+7):
   D=F(p-1,p*(q-1));check(0<=D<=F(1,q-1))
   for depth in range(6):
    for s in range(depth+1):
     f=N*F(1,p)*(1-F(1,p**s));y=f+N*D*(F(1,q**depth)-1)
     check(0<=f-y<=N*D)
# Real orthonormal finite models. Matrix identities checked on every basis vector.
for n in range(2,9):
 basis=[unit(n,i) for i in range(n)]
 for i,j,k in product(range(n),repeat=3):
  if i==j or i==k:continue
  for x in basis:
   lhs=sub(outer(basis[j],basis[i],outer(basis[k],basis[i],x)),outer(basis[k],basis[i],outer(basis[j],basis[i],x)))
   check(lhs==outer(basis[k],basis[j],x))
 for i in range(n-1):
  a,b=basis[i:i+2];J=lambda x:outer(b,a,x);Q=lambda x:tuple(v if j<=i else F(0) for j,v in enumerate(x))
  check(J(a)==b);check(J(b)==scale(-1,a));check(Q(J(a))!=J(Q(a)))
  for x in [add(scale(2,a),scale(3,b)),a,b]:check(J(J(x))==scale(-1,x));check(dot(J(x),J(x))==dot(x,x))
# Sharp outer norm identity: use rational ambient coordinates and Lagrange identity.
rng=random.Random(60006)
for n in range(2,7):
 for _ in range(35):
  a,u,x=[tuple(F(rng.randrange(-5,6),rng.randrange(1,6)) for _ in range(n)) for _ in range(3)]
  aa,uu,au=dot(a,a),dot(u,u),dot(a,u);mu=aa*uu-au*au
  check(mu>=0);z=outer(a,u,x);check(dot(z,z)<=mu*dot(x,x))
  z=outer(a,u,u);check(dot(z,z)==mu*uu)
# Split vs complex, neutral form, paired cuts; exact finite real models.
for pairs in range(1,6):
 n=2*pairs;J=lambda x:tuple(z for k in range(pairs) for z in (-x[2*k+1],x[2*k]));K=lambda x:tuple(v if i%2==0 else -v for i,v in enumerate(x))
 for x in [unit(n,i) for i in range(n)]:
  check(J(J(x))==scale(-1,x));check(K(K(x))==x);check(J(K(x))==scale(-1,K(J(x))))
 for cut in range(n+1):
  Q=lambda x:tuple(v if i<cut else F(0) for i,v in enumerate(x))
  check(all(Q(J(unit(n,i)))==J(Q(unit(n,i))) for i in range(n))==(cut%2==0))
print(f'PASS {checks} exact assertions; finite algebra/scalar models, not kernel or Omega execution')
