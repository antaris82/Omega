from fractions import Fraction as Q
from math import comb, sqrt
from itertools import product
import random
rng=random.Random(196)
checks=0
def E(x):return sum(t*t for t in x)
def B(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def weights(n,w,q):
 a=[comb(n,k)*w**k*(1-w)**(n-k) for k in range(n+1)]
 b=[comb(n,j)*q**j*(1-q)**(n-j) for j in range(n+1)]
 return tuple(sum(a[k]*b[j] for k,j in product(range(n+1),repeat=2) if test(k,j)) for test in (lambda k,j:k>j,lambda k,j:k<j,lambda k,j:k==j))
L,R,T=weights(3,Q(16,25),Q(1,2));s=Q(24,25)
assert (L,R,T)==tuple(Q(k,125000) for k in (60208,27567,37225));assert weights(3,Q(9,25),Q(1,2))==(R,L,T)
checks+=2
# Exact rational witness to the optimal coarse-read tolerance bracket.
# For epsilon below half the gap, the maximal possible Bhattacharyya overlap
# under symmetric per-read error is T+2 sqrt((L-epsilon)(R+epsilon)).
lo,hi=Q(13756465,10**9),Q(13756467,10**9)
assert 4*(L-lo)*(R+lo)<(s-T)**2<4*(L-hi)*(R+hi); checks+=2
for a,b in [(2,3),(5,7),(12,17),(17,24)]:
 d=(2*a*b*(s-1)+2*(a*b-a*a)*L-2*(b*b-a*b)*R)/(2*(b*b-a*a));assert d<lo; print('rational overlap lower bound',a,b,d,float(d));checks+=1
assert Q(625,1801)*(1+s+s*s)==1;checks+=1
print('optimal symmetric visible fraction error bracket:',lo,hi)
print('signed-bank energy-gain cap N=3:',Q(625,1801))
# Full polynomial five-probe identity and four-source sharp identity.
for _ in range(500):
 vec=lambda:tuple(Q(rng.randint(-8,8),rng.randint(1,9)) for _ in range(4))
 c,l,q=vec(),vec(),vec();t=Q(rng.randint(2,10),11)
 def m(t):return (E(add(add(c,scale(t,l)),scale(t*t,q)))+E(add(add(c,scale(-t,l)),scale(t*t,q))))/2
 assert m(t)-E(c)-t*t*(m(Q(1))-E(c))==t*t*(t*t-1)*E(q);checks+=1
 lu,lv,ru,rv=vec(),vec(),vec(),vec()
 a,b=Q(4,5),Q(3,5);alpha,beta=a*a,b*b
 def pair(u,v,a,b):return E(add(scale(a,u),scale(b,v)))+E(add(scale(a,u),scale(-b,v)))
 W=pair(ru,rv,a,b)+pair(lu,lv,b,a);tot=W+pair(lu,lv,a,b)+pair(ru,rv,b,a)
 assert W-beta*tot==2*(alpha-beta)*(E(ru)+E(lv));assert W>=beta*tot;checks+=2
# Controlled rotations: unit controls, target arbitrary, inverse and pairing change.
for i in range(-10,11):
 a,b=Q(1-i*i,1+i*i),Q(2*i,1+i*i)
 for j in range(-5,6):
  u,v=Q(j,7),Q(j+2,9); A,D=a*u-b*v,b*u+a*v
  assert E((A,D))==E((u,v));assert (a*A+b*D,-b*A+a*D)==(u,v);checks+=2
# Fixed signed word bank on prepared slice: overlap s^N and unit energy;
# source controls, residual and bank all accounted for separately.
x=(Q(4,5),Q(3,5)); y=x[::-1]; r=(Q(3,5),Q(4,5))
for n in range(1,7):
 def bank(z):
  z0=[Q(1)]
  for a,b in [z]*n+[r]*n:z0=[p*c for p in z0 for c in (a,b)]
  return z0
 xx,yy=bank(x),bank(y);assert E(xx)==E(yy)==1;assert B(xx,yy)==s**n;assert E(tuple(a-b for a,b in zip(xx,yy)))==2*(1-s**n);checks+=3
# Counterexample to trace normalisation in dependent features, on unit circle.
for i in range(-20,21):
 a,b=Q(1-i*i,1+i*i),Q(2*i,1+i*i);phi=(Q(1),a*a+b*b,a*a,b*b)
 assert B((Q(1),Q(-1),Q(0),Q(0)),phi)==0;checks+=1
print('PASS',checks,'exact rational assertions/groups; not kernel tests')
