"""Exact rational reference checks. This is not a Lean execution."""
from fractions import Fraction as F
from itertools import product
count=0
def check(x):
 global count
 assert x
 count+=1

def mul(A,B):return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def mv(A,x):return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def tr(A):return tuple(zip(*A))
def add(A,B):return tuple(tuple(a+b for a,b in zip(x,y)) for x,y in zip(A,B))
def neg(A):return tuple(tuple(-a for a in x) for x in A)
def eye(n):return tuple(tuple(F(i==j) for j in range(n)) for i in range(n))
def outer(x,y):return tuple(tuple(a*b for b in y) for a in x)
I=eye(2); W=((F(-3,5),F(4,5)),(F(4,5),F(3,5)))
check(mul(W,W)==I);check(mul(tr(W),W)==I)
K=tuple(tuple(a*a for a in row) for row in W)
e=(F(1),F(0));check(mv(K,e)==(F(9,25),F(16,25)));check(mv(mul(K,K),e)==(F(337,625),F(288,625)))
x=(F(3,5),F(4,5));y=(F(3,5),F(-4,5));check(tuple(t*t for t in x)==tuple(t*t for t in y))
check(mv(W,x)[1]**2==F(576,625));check(mv(W,y)[1]**2==0)
check(F(1)-sum(t*t for t in mv(K,e))==F(288,625))
# Full and pinched density dynamics have the same first diagonal, not the second.
def pinch(A):return tuple(tuple(a if i==j else F(0) for j,a in enumerate(row)) for i,row in enumerate(A))
def evolve(A):return mul(mul(W,A),tr(W))
for m in range(1,21):
 for n in range(-20,21):
  x=(F(m*m-n*n,m*m+n*n),F(2*m*n,m*m+n*n));rho=outer(x,x)
  check(sum(t*t for t in x)==1);check(evolve(evolve(rho))==rho)
  check(mv(K,tuple(t*t for t in x))==tuple(pinch(evolve(pinch(rho)))[i][i] for i in range(2)))
  check(add(pinch(evolve(evolve(rho))),neg(pinch(evolve(pinch(evolve(rho))))))==pinch(evolve(add(evolve(rho),neg(pinch(evolve(rho)))))))
# Rational sign crossing / chord identity for actual spectral range.
# Coordinates x,y with energy x^2 + eta*y^2 = 1; the normalized second
# coordinate is sqrt(eta)*y but is never evaluated in this test.
for q in range(2,61):
 for f in (q+1,q+2,q+9,4*q):
  for k in (1,2,4):
   l=F(f-q,f-1)*F(1-F(1,q**(2*k)),q+1); eta=l*(1-l); a=1-2*l
   check(F(q-1,q**3)<=l<F(1,q+1));check(4*l>F(1,q*q));x,y=F(1),F(0);witness=None
   for n in range(1,2*q+1):
    xx,yy=a*x-2*eta*y,2*x+a*y
    check(xx*xx+eta*yy*yy==1);check((xx-x)**2+eta*(yy-y)**2==4*l)
    if xx<=0:
     check(yy>0);check(min(x*x,xx*xx)<=l);witness=n if xx*xx<=x*x else n-1;check(witness>0);break
    check(xx<x and yy>y);x,y=xx,yy
   check(witness is not None and witness<=2*q)
# Distinct histories: discarded return identity for independent rational operators.
P=((F(1),F(0)),(F(0),F(0)));R=add(I,neg(P))
for m,n in product(range(1,9),repeat=2):
 u=(F(m*m-n*n,m*m+n*n),F(2*m*n,m*m+n*n));U=add(tuple(tuple(2*a for a in row) for row in outer(u,u)),neg(I))
 for V in (W,U,I):
  check(mul(mul(P,V),U)==add(mul(mul(mul(P,V),P),U),mul(mul(mul(P,V),R),U)))
print(f'PASS {count} exact rational reference-model assertions')
