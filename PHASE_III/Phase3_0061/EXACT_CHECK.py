from fractions import Fraction as Q
from random import Random
R=Random(610);checks=0
def check(x):
 global checks
 assert x;checks+=1
for _ in range(500):
 a,b,r,s,e,c=(Q(R.randint(-10,10),R.randint(1,8)) for i in range(6))
 check(2*(a+b)**2+(a-2*b)**2==3*a*a+6*b*b)
 check(2*(a+b)**2<=3*a*a+6*b*b)
 check(r*r+(r*s*c)**2+r*r*s*s*(e-c*c)==r*r*(1+s*s*e))
 check(a*b-(r*s)==(a*b+r*s)-2*r*s)
for k in range(1,40):
 eps=Q(1,2**k)
 check(Q(1,2**(2*k+3))<=eps/16)
 check(Q(3,2)*eps/2+3*eps/16==Q(15,16)*eps)
 check(3*eps/2+6*eps/16<=2*eps)
check((Q(7,10)+Q(7,20))**2>1)
check(Q(7,10)**2<=Q(1,2) and Q(7,20)**2<=Q(1,8))
for q in range(2,9):
 for s in range(2,10):
  c=Q(1,(q-1)**(s-1));r=Q(1,q**(s-1));limit=c/(1-r)
  for n in range(12):
   z=sum(Q(1,((q-1)*q**i)**(s-1)) for i in range(n))
   check((1-r)*z==c*(1-r**n))
   check(limit-z==c*r**n/(1-r))
   check(0<=limit-z<=Q(2,q**n)<=Q(2,2**n))
   if q==s==2:check(limit-z==Q(2,2**n))
 for _ in range(30):
  X=[Q(R.randint(-9,9),R.randint(1,5)) for _ in range(q*q)]
  means=[sum(X[i*q:(i+1)*q])/q for i in range(q)]
  low=[means[i//q] for i in range(q*q)];high=[x-y for x,y in zip(X,low)]
  apply=lambda v:[v[i]-sum(v[(i//q)*q:(i//q+1)*q])/Q(q+1) for i in range(q*q)]
  check(apply(low)==[a/Q(q+1) for a in low]);check(apply(high)==high)
  check(sum(a*b for a,b in zip(low,high))==0)
  check(sum(x*y for x,y in zip(X,apply(X)))==sum(x*x for x in low)/Q(q+1)+sum(x*x for x in high))
  check(q!=q+1)
print('PASS exact algebraic models:',checks,'assertions; no Lean/Omega execution')
