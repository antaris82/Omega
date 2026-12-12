from fractions import Fraction as F
from random import Random
from itertools import product
r=Random(90);checks=0
def check(x):
 global checks
 assert x
 checks+=1
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def mul(s,x):return tuple(s*a for a in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def E(x):return dot(x,x)
def project(v,basis):
 z=tuple(F(0) for _ in v)
 for e in basis:z=add(z,mul(dot(v,e)/E(e),e))
 return z
for d in range(3,8):
 for _ in range(30):
  basis=[]
  for i in range(d):
   x=tuple(F(r.randrange(-4,5)) for j in range(d));x=sub(x,project(x,basis))
   if E(x):basis.append(x)
  x=tuple(F(r.randrange(-5,6)) for j in range(d)); k=len(basis)//2
  w=project(x,basis[:k+1]);q=project(x,basis[:k]);rest=sub(x,w);err=sub(w,q)
  check(project(w,basis[:k])==q)
  check(project(q,basis[:k+1])==q)
  check(dot(rest,err)==0)
  check(E(sub(x,q))==E(rest)+E(err))
  check(E(x)==E(w)+E(rest))
  check(E(w)==E(q)+E(err))
  if len(basis)>k+1:
   v=basis[k];check(project(v,basis[:k])==tuple(F(0) for _ in v));check(project(v,basis[:k+1])==v)
# Independent finite telescoping enclosure for inverse-square tails.
for b,n,k in product(range(8),range(12),range(1,9)):
 m=b+n+3
 tail=sum(F(1,j*j) for j in range(m,m+k))
 check(F(1,m)-F(1,m+k)<=tail<=F(1,m-1)-F(1,m+k-1))
# Sharpness energy bookkeeping for the two-front radial-tail model.
# This checks the energy ratio, not membership in the named Lean carrier.
for q in range(2,20):
 u=F(2);t=F(2,q-1);z=(q-1)**2*t
 check(u+z==2*q);check(z==2*(q-1));check((u+z)/z==F(q,q-1))
# Loss due to a fixed projector persists even at exact finite resolution.
x=(F(0),F(1));e=(F(1),F(0));w=project(x,[e]);check(E(sub(x,w))==1);check(E(sub(w,w))==0)
print('PASS exact finite error and tail model:',checks)
