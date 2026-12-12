from fractions import Fraction as F
from itertools import product
import random
r=random.Random(63); count=0
def check(x):
 global count
 assert x
 count+=1
for m in range(1,8):
 for _ in range(30):
  a=[F(r.randint(1,8),r.randint(1,8)) for i in range(m)]
  x=[F(r.randint(-8,8),3) for i in range(m)]; y=[F(r.randint(-8,8),5) for i in range(m)]
  d=lambda v,w:sum(i*j for i,j in zip(v,w))
  mean=sum(d([s*t for s,t in zip(sig,a)],x)*d([s*t for s,t in zip(sig,a)],y) for sig in product((-1,1),repeat=m))/2**m
  check(mean==sum(t*t*u*v for t,u,v in zip(a,x,y)))
  u=[F(1,t) for t in a]; check(d(a,u)**2-sum(t*t*v*v for t,v in zip(a,u))==m*(m-1))
  if m>1:
   v=[F(1,a[0]),-F(1,a[1])]+[F(0)]*(m-2);check(d(a,v)**2-sum(t*t*w*w for t,w in zip(a,v))==-2)
for _ in range(300):
 x,y=[F(r.randint(-9,9),5) for i in range(2)]; t=F(r.randint(1,9),r.randint(1,9))
 check(2*x*y==2*(t*x)*(y/t))
 if t!=1:check(t*t!=1)
for p in range(1,6):
 for qs in product((2,3,4),repeat=p):
  Q=1
  for q in qs:Q*=q
  R=[]
  for j in range(p):
   z=1; v=F(0)
   for k in range(p):z*=qs[(j+k)%p];v+=F(1,z)
   R.append(v/(1-F(1,Q)))
  n=1
  for j,q in enumerate(qs):
   check(R[j]==(1+R[(j+1)%p])/q);check(0<R[j]<=1)
   lam=n*q/(1+R[(j+1)%p]);mult=n*(q-1)
   check(lam>=F(n*q,2));check(mult<=2*lam); n*=q
print('PASS exact rational assertions:',count)
