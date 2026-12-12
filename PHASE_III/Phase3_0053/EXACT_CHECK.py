from fractions import Fraction as Q
from random import Random
from itertools import product
rng=Random(353); checks=0
def ck(x):
 global checks
 assert x
 checks+=1
# Rational model of stable edge increments; no assertion of Lean execution.
for p in range(2,13):
 for C in (Q(1,7),Q(1),Q(5,3)):
  for n in range(15):
   q=p+n; d=C*C*(Q(1,q-1)-Q(1,q))
   for k in range(1,10):
    z=C*(Q(1,q)**k-Q(1,q+1)**k)
    a=Q(k)/C
    ck(0<=z<=a*d);ck(z*z/d<=a*a*d)
   ds=[C*C*(Q(1,p+i-1)-Q(1,p+i)) for i in range(n,n+12)]
   ck(sum(ds)==C*C*(Q(1,p+n-1)-Q(1,p+n+11)))
   for _ in range(12):
    depths=[rng.randrange(1,8) for j in range(rng.randrange(0,12))]
    f=[Q(rng.randrange(-9,10),rng.randrange(1,10)) for j in depths]
    g=[C*(Q(1,q+1)**k-Q(1,q)**k) if rng.randrange(2) else Q(0) for k in depths]
    K=sum(t*t for t in f)*sum((Q(k)/C)**2 for k in depths)
    ck(sum(t*u for t,u in zip(f,g))**2/d<=K*d)
# Actual orthogonal-coordinate algebra in finite rational model.
for _ in range(300):
 x=[Q(rng.randrange(-8,9),rng.randrange(1,9)) for i in range(12)]
 F={i for i in range(12) if rng.randrange(2)}; y=[v if i in F else Q(0) for i,v in enumerate(x)]
 ck(sum((a-b)**2 for a,b in zip(x,y))==sum(v*v for i,v in enumerate(x) if i not in F))
 ck(sum(v*v for v in x)==sum(v*v for v in y)+sum((a-b)**2 for a,b in zip(x,y)))
# A toy plane in R^3: W=span(3,0,4), rotation in first two coordinates.
# Plane intersects W only in zero, but is not orthogonal to W.
for t in range(-9,10):
 a=Q(1-t*t,1+t*t); d=Q(2*t,1+t*t)
 for r in range(-4,5):
  x=(Q(3*r,5),Q(0),Q(4*r,5)); y=(a*x[0],d*x[0],x[2]); c=Q(3,5)*y[0]+Q(4,5)*y[2]
  z=(Q(3,5)*c,Q(0),Q(4,5)*c)
  ck(sum(v*v for v in y)==sum(v*v for v in x));ck(sum(v*v for v in y)==c*c+sum((u-v)**2 for u,v in zip(y,z)))
  ck((c*c==r*r)==(x==y))
# Scalar form of the prospective global tail transfer inequality.
for a,b in product(range(-8,9),repeat=2):ck((a+b)**2<=2*a*a+2*b*b)
# Shell model: explicit rational tail bound and correct normalization; no zeta evaluation.
for p in range(2,15):
 for N in range(10):
  terms=[Q(q-1,4*q*(q+1)**2) for q in range(p+N,p+N+25)]
  ck(sum(terms)<=Q(1,4*(p+N)))
  for q in range(p+N,p+N+25):ck(Q(q-1,q*(q+1)**2)==Q(1,q+1)**2-Q(1,q)+Q(1,q+1)+Q(1,q+1)**2)
print('PASS',checks,'exact rational model assertions; not a kernel check')
