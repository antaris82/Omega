from fractions import Fraction as F
from itertools import product
import random
import sympy as s
count=0
def check(x):
    global count
    assert x
    count+=1
rng=random.Random(30002)
def norm(x): return (x.T*x)[0]
for p in range(2,9):
 for k in range(0,5):
  N=sum((F(1,p**(2*i)) for i in range(k)),F(0)); A=N*F(p-1,p*p); C=A*(p-1)
  for q in range(p,p+7):
   lam=lambda t:N*F((p-1)*(t-p),p*p*(t-1))
   check(lam(q)==A*(1-F(p-1,q-1)))
   for r in range(q+1,q+7):
    delta=lam(r)-lam(q)
    check(delta==C*(F(1,q-1)-F(1,r-1)))
    check(0<=delta<=C/F(q-1))
    check((delta>0)==(k>0))
    for t in (0,3,7):
     eps=F(1,2**t); m=C*N/eps; M=(m.numerator+m.denominator-1)//m.denominator
     d=max(p,M+2); check(C*N/F(d-1)<=eps)
   # finite geometric sums for the radial candidate (not a proof of global representation)
   for h in range(1,5):
    check(sum((F((p-1)**2,p**(j+3)) for j in range(h)),F(0))+F(p-1,p**(h+2))==F(p-1,p*p))
    check(sum((F((p-1)**2,p*p*q**(j+1)) for j in range(h)),F(0))+F((p-1)**2,p*p*(q-1)*q**h)==F((p-1)**2,p*p*(q-1)))
for _ in range(36):
 d=4; I=s.eye(d); u=s.Matrix([rng.randint(-4,4) for _ in range(d)])
 if norm(u)==0: continue
 R=u*u.T/norm(u); v=s.Matrix([rng.randint(-4,4) for _ in range(d)])
 if norm(v)==0: continue
 T=(2*R-I)*(2*v*v.T/norm(v)-I); X=s.Matrix([rng.randint(-4,4) for _ in range(d)]); Y=s.Matrix([rng.randint(-4,4) for _ in range(d)])
 for j in (0,1,2,3):
  A=T**j; B=A*X
  check(norm(B-R*A*R*X)==norm((I-R)*B)+norm(R*A*(I-R)*X))
  check(norm(B-R*A*R*X)<=norm((I-R)*B)+norm((I-R)*X))
 Z=(T+T.T)*Y-X
 check(norm(Z-T*Y)==norm(Y-T*X));check(norm(Z-T.T*Y)==norm(Y-T.T*X))
 v=(I-R)*v; w=(I-R)*Y; J=lambda a,b:a*b.T-b*a.T
 check(J(v,u)*J(w,u)-J(w,u)*J(v,u)==norm(u)*J(w,v))
 # finite nested orthogonal increments independent
 d=5; basis=s.eye(d); U=s.Matrix([1,2,3,4,5]); Q=[s.diag(*([1]*j+[0]*(d-j))) for j in range(d+1)]
 V=[(Q[j+1]-Q[j])*U for j in range(d)]
 check(s.Matrix.hstack(*V).rank()==d)
 for i,j in product(range(d),repeat=2): check(((V[i].T*V[j])[0]==0)==(i!=j))
print('PASS exact algebra/model assertions:',count)
