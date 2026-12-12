from fractions import Fraction as F
from itertools import product
import random
N=0
def ck(v):
 global N
 assert v;N+=1

def matmul(A,B):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*B)] for r in A]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def outer(a,b):return [[x*y for y in b] for x in a]
def mv(A,x):return [dot(r,x) for r in A]
def add(a,b):return [x+y for x,y in zip(a,b)]
def sub(a,b):return [x-y for x,y in zip(a,b)]
def det(a,b,c):return a[0]*(b[1]*c[2]-b[2]*c[1])+a[1]*(b[2]*c[0]-b[0]*c[2])+a[2]*(b[0]*c[1]-b[1]*c[0])
for m in range(2,13):
 for w in product(range(-1,2),repeat=m-1):
  # complete finite tridiagonal skew search, weights in {-1,0,1}
  diag=all((w[i-1]**2 if i else 0)+(w[i]**2 if i<m-1 else 0)==1 for i in range(m))
  sq=diag and all(w[i]*w[i+1]==0 for i in range(m-2))
  if sq:ck(m%2==0 and all(abs(x)==(1 if i%2==0 else 0) for i,x in enumerate(w)))
  if sq and all(x>=0 for x in w):ck(w==tuple(1 if i%2==0 else 0 for i in range(m-1)))
  if m%2:ck(not sq)
# actual scalar arity model; not a computation of Omega response
for p in range(2,10):
 for k in range(1,8):
  N0=sum(F(1,p**(2*i)) for i in range(k)); C=(1-F(1,p**(2*k)))*F(p-1,p+1)
  ds=[N0*C/F((p+i-1)*(p+i)) for i in range(12)]
  for i in range(11):
   for j in range(i+1,12):
    ck(ds[i]*ds[j]>0);ck(ds[j]<ds[i])
    if j>i+1:ck(ds[i]*ds[j]<ds[i]*ds[i+1])
# maximum-weight matching on ordered finite prefixes, weights d_i d_j
# pairings generated independently of the adjacent construction
def matches(I):
 if not I:
  yield ();return
 for j in I[1:]:
  for rest in matches(tuple(i for i in I[1:] if i!=j)):yield ((I[0],j),)+rest
for m in range(2,12,2):
 for p in (2,3,7):
  w=[F(1,(p+i-1)*(p+i)) for i in range(m)]
  opt=sum(w[i]*w[i+1] for i in range(0,m,2))
  for M in matches(tuple(range(m))):
   val=sum(w[i]*w[j] for i,j in M)
   ck(val<=opt);ck((val==opt)==(M==tuple((i,i+1) for i in range(0,m,2))))
# residual rank/mixed outer bounds in rational finite Euclidean model
r=random.Random(31014)
for _ in range(2000):
 z=[F(r.randint(-6,6),r.randint(1,7)),F(r.randint(-6,6),r.randint(1,7)),F(0),F(0)]
 a=[F(0),F(0),F(r.randint(-6,6),r.randint(1,7)),F(r.randint(-6,6),r.randint(1,7))]
 x=[F(r.randint(-6,6),r.randint(1,7)) for _ in range(4)]
 e=[F(1),F(0),F(0),F(0)];w=add(z,a);beta=dot(a,a);zz=dot(z,z);xx=dot(x,x)
 diff=sub(mv(outer(w,w),x),mv(outer(z,z),x));rhs=add(mv(outer(a,w),x),mv(outer(z,a),x))
 ck(diff==rhs);ck(dot(diff,diff)==beta*dot(w,x)**2+zz*dot(a,x)**2);ck(dot(diff,diff)<=beta*(2*zz+beta)*xx)
 for u,v,uu,vv in [(w,e,z,e),(e,w,e,z)]:
  d=sub(mv(outer(u,v),x),mv(outer(uu,vv),x));ck(dot(d,d)<=beta*xx)
 v=[[F(r.randint(-4,4),r.randint(1,5)) for _ in range(3)] for j in range(3)];vr=[[x,y,-z] for x,y,z in v]
 ck(det(*vr)==-det(*v))
print('PASS',N,'exact model assertions; finite algebra/scalar model only')
