from fractions import Fraction as F
from itertools import product
count=0
def check(x):
 global count
 assert x
 count+=1
def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def mul(A,B): return tuple(tuple(dot(a,b) for b in zip(*B)) for a in A)
def add(A,B): return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def neg(A): return tuple(tuple(-x for x in a) for a in A)
def proj(v): return tuple(tuple(x*y/dot(v,v) for y in v) for x in v)
I=((F(1),F(0)),(F(0),F(1)))
vs=[tuple(map(F,v)) for v in product(range(-3,4),repeat=2) if v!=(0,0)]
for u,v in product(vs,repeat=2):
 P,Q=proj(u),proj(v)
 A=add(P,neg(Q)); B=add(add(P,Q),neg(I)); K=add(mul(P,Q),neg(mul(Q,P)))
 for X in (A,B,K):
  XX=mul(X,X)
  for T in (P,Q): check(mul(XX,T)==mul(T,XX))
for b,c in product(range(1,9),repeat=2):
 # Shared oriented edge 0; each shell's remaining edges disjoint.
 # Balance is sum of coordinates zero, after changing signs as needed.
 n=b+c+1
 e=[F(0)]*n;e[0]=F(1)
 def shell(indices):
  avg=sum((e[i] for i in indices),F(0))/len(indices)
  return tuple(e[i]-avg if i in indices else F(0) for i in range(n))
 x=shell(list(range(b+1)));y=shell([0]+list(range(b+1,n)))
 check(dot(x,y)==x[0]*y[0]); check(dot(x,x)==F(b,b+1));check(dot(y,y)==F(c,c+1))
 check(dot(x,y)**2/(dot(x,x)*dot(y,y))==F(b*c,(b+1)*(c+1)))
# Adjacent q/r boundary correction: scalar limit identity, not a global projector test.
for q in range(2,10):
 for r in range(q+1,11):
  a=F(1);v=a*F(q-1,q);y0=v+v/(r-1)
  lam=(a-y0)*F(q-1,q)
  check(lam==F((q-1)*(r-q),q*q*(r-1)))
print('R163 exact finite-model assertions PASS:',count)
