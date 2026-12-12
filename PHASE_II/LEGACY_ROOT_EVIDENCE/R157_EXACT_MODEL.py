from fractions import Fraction as Q
from itertools import product
from random import Random
checks=0
def check(p):
 global checks
 assert p
 checks+=1

def solve(q,H,boundary):
 affine={w:(Q(0),v) for w,v in boundary.items()}
 for h in range(H-1,0,-1):
  for w in product(range(q),repeat=h):
   cs=[affine[w+(i,)] for i in range(q)]
   den=q+1-sum(c for c,d in cs)
   affine[w]=(1/den,sum(d for c,d in cs)/den)
 cs=[affine[(i,)] for i in range(q)]
 val={():sum(d for c,d in cs)/(q-sum(c for c,d in cs))}
 for h in range(1,H+1):
  for w in product(range(q),repeat=h):
   c,d=affine[w];val[w]=c*val[w[:-1]]+d
 check(q*val[()]==sum(val[(i,)] for i in range(q)))
 for w in val:
  if len(w)==H:check(val[w]==boundary[w])
  elif w:check((q+1)*val[w]==val[w[:-1]]+sum(val[w+(i,)] for i in range(q)))
 return val
for H in range(2,10):
 a=1-Q(1,3**(H-1))
 g={w:2*a if w[0]==0 else Q(0) for w in product(range(2),repeat=H)}
 v=solve(2,H,g)
 check(v[()]==a)
 check(v[()]-v[(0,)]==-a/(2*(1-Q(1,2**H))))
 check(v[()]-v[(0,)]!=0)
 check(abs((v[()]-v[(0,)])+Q(1,2))<=Q(1,2**(H-1)))
for k in range(20):
 for H in range(k+5,k+20):
  pos=Q(1,2**H)-2*Q(1,3**(H-1));neg=-Q(1,2**H)
  check(pos**2<=Q(1,2**k));check(neg**2<=Q(1,2**k))
# Independent rational finite-dimensional orthogonal projection model.
rng=Random(157)
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
sub=lambda x,y:tuple(a-b for a,b in zip(x,y))
scale=lambda c,x:tuple(c*a for a in x)
for _ in range(400):
 v,w,x,y=[tuple(Q(rng.randrange(-4,5)) for _ in range(4)) for _ in range(4)]
 if not dot(v,v) or not dot(w,w):continue
 P=lambda z:scale(dot(v,z)/dot(v,v),v)
 R=lambda z:scale(dot(w,z)/dot(w,w),w)
 K=lambda z:sub(P(R(z)),R(P(z)))
 kx=K(x);ky=K(y);kkx=K(kx)
 check(dot(kx,y)==-dot(x,ky));check(dot(kx,x)==0)
 check(dot(kx,kx)==-dot(x,kkx));check((not any(kx))==(not any(kkx)))
print('PASS R157 exact rational checks:',checks)
