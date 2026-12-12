from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(43);count=0
def check(p):
 global count
 assert p
 count+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def scale(r,a):return tuple(r*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def en(a):return dot(a,a)
def J(a):return tuple(v for i in range(0,len(a),2) for v in (-a[i+1],a[i]))
def C(z,a):return add(scale(z[0],a),scale(z[1],J(a)))
def h(a,b):return dot(a,b),dot(J(a),b)
for n in (2,4,8,16,24):
 units=[tuple(F(i==j) for i in range(n)) for j in range(n)]
 for _ in range(100):
  a=units[rng.randrange(n)]
  b=tuple(F(rng.randint(-6,6),rng.randint(1,9)) for _ in range(n))
  q=h(a,b);p=C(q,a)
  z=(F(rng.randint(-6,6),7),F(rng.randint(-6,6),11))
  d=sub(b,p);w=C(sub(q,z),a)
  check(h(a,d)==(0,0));check(dot(w,d)==0)
  check(en(sub(b,C(z,a)))==en(d)+en(sub(q,z)))
  check(en(sub(b,p))<=en(sub(b,C(z,a))))
  check((en(sub(b,p))==en(sub(b,C(z,a))))==(z==q))
  k=rng.randrange(10);r=F(1,2**(k+1));rad=r/2
  pts=[add(b,scale(r,e)) for e in units]
  for i,v in enumerate(pts):
   check(en(sub(v,b))==r*r);check(en(sub(v,b))<(2*r)**2)
   for j,w in enumerate(pts):
    check(en(sub(v,w))==(2*r*r if i!=j else 0))
  # arbitrary finite probe centers; a fine open ball cannot cover two separated points
  centers=pts+[tuple(F(rng.randint(-6,6),rng.randint(1,9)) for _ in range(n)),b]
  for center in centers:
   check(sum(en(sub(v,center))<rad*rad for v in pts)<=1)
  # exact finite cover obstruction by explicit incidence count
  check(sum(any(en(sub(v,center))<rad*rad for center in centers[:-3]) for v in pts)<n)
  check(en(sub(b,b))==0)
  # non-unit base point invalidates unnormalized projection law
  a2=scale(F(2),a)
  check(h(a2,C((F(1),F(0)),a2))==(4,0))
print('PASS exact rational reference assertions',count)
