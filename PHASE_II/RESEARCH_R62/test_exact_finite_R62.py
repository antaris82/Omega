#!/usr/bin/env python3
"""Independent exact rational arithmetic sanity tests; never a Lean proof."""
from fractions import Fraction
from itertools import product
checks=0
samples=[[],[0],[1,-2],[1,0,3],[2,-1,0,4]]
for x0 in samples:
 for y0 in samples:
  if len(x0)!=len(y0):continue
  x=[Fraction(z) for z in x0];y=[Fraction(z) for z in y0]
  E1=sum((z*z for z in x),Fraction(0))
  E2=sum((z*z for z in y),Fraction(0))
  EUV=sum(((a+b)**2 for a,b in zip(x,y)),Fraction(0))
  cross=(EUV-E1-E2)/2
  simple=sum((a*b for a,b in zip(x,y)),Fraction(0))
  assert cross==simple
  assert cross*cross<=E1*E2
  checks+=1
for x,y in product(range(-2,3),repeat=2):
 assert Fraction(x+y)**2 == Fraction(x*x)+2*x*y+Fraction(y*y)
 checks+=1
three=[0,1,2]
assert len(set(three))==3
for b in range(3,8):
 assert all(0<=k<b for k in three)
 assert Fraction(-1,b)!=0
 checks+=1
print(f'PASS exact rational finite samples={checks}, no theorem or constructive general completeness inferred')
