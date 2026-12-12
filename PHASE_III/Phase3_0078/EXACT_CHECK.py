from fractions import Fraction as F
from itertools import product
import random
rng=random.Random(78); checks=0
def eq(a,b):
 global checks
 assert a==b,(a,b);checks+=1
def dot(x,y):return sum((v*y.get(e,0) for e,v in x.items()),F(0))
def diff(x,y):return {e:x.get(e,0)-y.get(e,0) for e in x.keys()|y.keys()}
def words(q,n):return product(range(q),repeat=n)
def normal(q,w):return {w:-1,**{w+(i,):1 for i in range(q)}}
def stage(q,h):
 r=F(1,q);x={():-r}
 for n in range(1,h+2):
  for w in words(q,n):x[w]=r**n*(1-r) if n<=h else r**n
 return x
def limit_on(q,edges):
 r=F(1,q);return {w:(-r if not w else r**len(w)*(1-r)) for w in edges}
for q in range(2,7):
 r=F(1,q);C={():F(-1)}
 for h in range(4):
  x=stage(q,h);l=limit_on(q,x);R=diff(C,l)
  eq(dot(diff(C,x),diff(C,x)),1-r+r**(h+2))
  tail=r**(h+2)*(1-r)
  # Tail beyond the final included edge level h+1: q^n edges, squared drops r^(2n)(1-r)^2.
  eq(dot(l,l)+tail,r);eq(dot(R,R)+tail,1-r)
  eq(dot(diff(x,l),diff(x,l))+tail,r**(h+2))
  for n in range(h+1):
   for w in words(q,n):
    z=normal(q,w);rv=diff(C,limit_on(q,z));eq(dot(rv,z),0)
    if n<h:eq(dot(diff(C,x),z),0)
  for _ in range(25):
   y={}
   for k in range(12):
    w=tuple(rng.randrange(q) for i in range(rng.randrange(h+1)));a=F(rng.randrange(-7,8),rng.randrange(1,8))
    for e,v in normal(q,w).items():y[e]=y.get(e,0)+a*v
   eq(dot(diff(C,limit_on(q,y)),y),0)
  # Explicit cross check of the actual finite truncation, not an orthogonal projection at its final depth.
  for w in words(q,h):
   eq(dot(diff(C,x),normal(q,w)),-r**(h+1))
print(f'PASS {checks} exact rational assertions')
