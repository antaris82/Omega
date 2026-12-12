from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(5501)
checks=0
def check(a,b):
 global checks
 assert a==b,(a,b)
 checks+=1
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mat(A,x):return tuple(dot(row,x) for row in A)
w=(F(3,5),0,F(4,5),0)
v=(0,F(3,5),0,F(4,5))
def P(x):return add(scale(dot(w,x),w),scale(dot(v,x),v))
def Q(x):return sub(x,P(x))
zero=(0,)*4
for _ in range(600):
 x=tuple(F(rng.randint(-9,9),rng.randint(1,9)) for _ in range(4))
 y=tuple(F(rng.randint(-9,9),rng.randint(1,9)) for _ in range(4))
 S=tuple(tuple(F(rng.randint(-5,5),rng.randint(1,5)) for _ in range(4)) for _ in range(4))
 T=tuple(tuple(F(rng.randint(-5,5),rng.randint(1,5)) for _ in range(4)) for _ in range(4))
 check(add(P(x),Q(x)),x);check(P(Q(x)),zero);check(Q(P(x)),zero);check(Q(Q(x)),Q(x))
 check(dot(x,y),dot(P(x),P(y))+dot(Q(x),Q(y)))
 tx=mat(T,x)
 check(P(mat(S,tx)),add(P(mat(S,P(tx))),P(mat(S,Q(tx)))))
 n=rng.randint(-8,8);u=F(n);a=(1-u*u)/(1+u*u);d=2*u/(1+u*u)
 def rot(z):return (a*z[0]-d*z[1],d*z[0]+a*z[1],z[2],z[3])
 def inv(z):return (a*z[0]+d*z[1],-d*z[0]+a*z[1],z[2],z[3])
 x=P(x);tx=rot(x);ret=P(inv(P(tx)))
 check(inv(tx),x);check(dot(x,ret),dot(P(tx),P(tx)))
 check(dot(x,x),dot(x,ret)+dot(Q(tx),Q(tx)))
 check(ret==x,tx==x)
 # Joint transport of projector and vector: algebraic covariance, no coordinate-free Ω claim.
 def pt(z):return rot(P(inv(z)))
 check(pt(tx),rot(P(x)))
 check(dot(tx,pt(tx)),dot(x,P(x)))
for p in range(2,31):
 s=F(0); ss=F(0)
 for n in range(80):
  q=p+n
  a2=F(q-1,4*q*(q+1)**2)
  # quotient of squared root-edge increment by its actual increment energy
  C=F(7,11);delta=C*(F(1,q+1)-F(1,q));inc=C*C*(F(1,q-1)-F(1,q))
  check(delta*delta/(4*inc),a2)
  check(4*a2,-F(1,q)+F(1,q+1)+F(2,(q+1)**2))
  check(a2<=F(1,4*q*(q+1)),True)
  s+=a2;ss+=F(1,(q+1)**2)
  check(2*s,ss-F(1,2*p)+F(1,2*(q+1)))
print(f'PASS {checks} exact rational checks (finite projector/rotation model and scalar series identities; not Lean or actual Omega profile validation)')
