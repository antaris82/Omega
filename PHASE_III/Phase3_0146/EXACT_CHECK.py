from fractions import Fraction as Q
from itertools import product
c,d=Q(4,5),Q(3,5);r=c*c
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def step(h,out,b):return c*h-d*b,[d*h+c*b]+out
def score(a,b):
 n=max(len(a),len(b)); return sum((( (a[j] if j<len(a) else 0)+(b[j] if j<len(b) else 0))/2)**2 for j in range(n))
for hold in (True,False):
 h=Q(int(hold));out=[];previous=Q(0)
 for n in range(1,41):
  old=out;h,out=step(h,out,Q(int(not hold and n==1)))
  s=score(out,old)
  check(sum(x*x for x in out)+h*h==1)
  check(s>=previous and s<=1)
  if hold:check(s==Q(9,10)-Q(81,100)*r**(n-1))
  elif n==1:check(s==Q(4,25))
  else:check(s==Q(1,2)-Q(729,2500)*r**(n-2))
  previous=s
# Finite polynomial of the actual unitary: coefficients of |f|^2.
a,b,e=Q(5,16),Q(6,16),Q(5,16)
check(a+b+e==1)
u=a*a+b*b+e*e
check(u==Q(43,128));check(u+2*(a*b+b*e)*c+2*a*e*c*c==Q(107,128))
# Test monotonicity on a finite window of the chosen unitary scattering model;
# one-way outgoing transport, all initial components included in the energy balance.
for h0,i0,i1,o0 in product(map(Q,[-1,0,1]),repeat=4):
 h=h0;out=[o0];prevscore=None
 for n in range(1,7):
  old=out;h,out=step(h,out,[i0,i1][n-1] if n<=2 else Q(0))
  s=score(out,old)
  if prevscore is not None:check(s>=prevscore)
  prevscore=s
print(f'PASS {checks} exact rational checks (finite scattering model; not Lean kernel)')
