#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
c,s=Q(-3,5),Q(4,5)
checks=0
def check(p):
 global checks
 assert p
 checks+=1
def unit(k,j):return {(k,j):Q(1)}
def lin(v,a):return {k:a*w for k,w in v.items() if a*w}
def add(*vs):
 r={}
 for v in vs:
  for k,w in v.items():r[k]=r.get(k,0)+w
 return {k:w for k,w in r.items() if w}
def ip(v,w):return sum(a*w.get(k,0) for k,a in v.items())
def L(k,j):
 if j==0:
  if k=='x':return {('x',0):c,('y',1):s}
  return {('x',0):s,('y',1):-c}
 if k=='x' and j==-1:return unit('x',1)
 return lin(unit(k,j+1),-1)
def inv(k,j):
 if (k,j)==('x',0):return {('x',0):c,('y',0):s}
 if (k,j)==('y',1):return {('x',0):s,('y',0):-c}
 if (k,j)==('x',1):return unit('x',-1)
 return lin(unit(k,j-1),-1)
def act(f,v):return add(*(lin(f(*k),a) for k,a in v.items()))
bank=list(product('xy',range(-12,13)))
for a in bank:
 check(act(inv,L(*a))==unit(*a));check(act(L,inv(*a))==unit(*a))
 for b in bank:check(ip(L(*a),L(*b))==int(a==b))
print('PASS exact signed bank unitary and inverse:',checks)
n0=checks
v=unit('x',0);w=v
for n in range(1,33):
 v=act(L,v);w=act(inv,w)
 check(v==add({('x',0):c**n},{('y',j):s*(-1)**(j-1)*c**(n-j) for j in range(1,n+1)}))
 check(w==add({('x',0):c**n},{('y',1-j):s*(-1)**(j-1)*c**(n-j) for j in range(1,n+1)}))
 check(ip(v,v)==ip(w,w)==1)
 check(sum(a*a for (k,j),a in v.items() if j>0)==1-c**(2*n))
 check(v.get(('x',0),0)==w.get(('x',0),0)==c**n)
 for m in range(33):check(c**(n+m)==c**n*c**m)
print('PASS exact prepared compression and bilateral escape:',checks-n0)
n0=checks
for a,b in product([Q(i,7) for i in range(-7,8)],repeat=2):
 v=c*a+s*b;e=s*a-c*b
 check(v*v+e*e==a*a+b*b)
for n in range(33):
 v=unit('y',-n)
 for j in range(n):
  check(v.get(('x',0),0)==0);v=act(L,v)
 check(act(L,v).get(('x',0),0)==s*(-1)**n)
print('PASS exact driven recurrence and arbitrarily delayed finite inputs:',checks-n0)
n0=checks
# Ancestry law is an analytic input from Dot, not derived by this checker.
epsinf=Q(23,192)
def eps(m):return Q(1,8)-sum(Q(1,4)**j for j in range(m+1))/256
for m in range(41):
 check(eps(m)==epsinf+Q(1,192)*Q(1,4)**(m+1))
 check((4*eps(m+1)-eps(m))/3==epsinf)
 for a,b in product([Q(i,5) for i in range(-5,6)],repeat=2):
  D0=eps(m+1)*a*a+b*b;D1=eps(m)*a*a+b*b
  C=(4*D0-D1)/3
  check((C-epsinf*(a*a+b*b))/(1-epsinf)==b*b)
check((s-c)**2/2==Q(49,50));check((s+c)**2/2==Q(1,50))
# Orthogonal bands from Dot: coefficients of T y.
weights=[Q(3,4),Q(1,8),Q(1,8)]; coeff=[Q(1,2),Q(-5,2),Q(-1,2)]
check(sum(w*a*a for w,a in zip(weights,coeff))==1)
check(sum(w*a for w,a in zip(weights,coeff))==0)
print('PASS conditional rational readout calibration and routing:',checks-n0)
print('TOTAL',checks,'exact finite assertions. Not a Lean or global-carrier proof.')
