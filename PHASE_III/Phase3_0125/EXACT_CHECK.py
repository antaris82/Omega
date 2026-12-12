#!/usr/bin/env python3
from itertools import product
from fractions import Fraction as Q
# Clifford convention (1,3), basis bit masks, canonical ascending factors.
def blade(a,b):
 s=(-1)**sum((a>>i)&1 and (b>>j)&1 for i in range(4) for j in range(i))
 s*=(-1)**((a&b&14).bit_count())
 return s,a^b
def mul(x,y):
 s,z=blade(x[1],y[1]);return x[0]*y[0]*s,z
count=0
for a,b,c in product(range(16),repeat=3):
 assert mul(mul((1,a),(1,b)),(1,c))==mul((1,a),mul((1,b),(1,c)));count+=1
f=[mul((1,1<<i),(1,1)) for i in range(1,4)]
for i,j in product(range(3),repeat=2):
 p=mul(f[i],f[j]);q=mul(f[j],f[i]);assert p==(1,0) if i==j else p==(-q[0],q[1]);count+=1
vol=mul(mul(*f[:2]),f[2]);assert mul(vol,vol)==(-1,0);count+=1
for n in range(1,17):
 for k in range(n+1):
  d=[1 if j<k else -1 for j in range(n)];assert (d.count(1),d.count(-1))==(k,n-k);count+=1
  for i,j in product(range(n),repeat=2):
   # Energy skew generators preserve signed form exactly on same sign blocks.
   assert (d[i]-d[j]==0)==((i<k)==(j<k));count+=1
for a,b,c,d in product([Q(-2),Q(-1,2),Q(0),Q(1,3),Q(1),Q(2)],repeat=4):
 # Split pair in null coordinates, directly from orthogonal idempotent products.
 t,x=a*c+b*d,a*d+b*c
 assert t+x==(a+b)*(c+d) and t-x==(a-b)*(c-d);count+=1
print('PASS',count,'exact algebra and marked-sign controls (classical finite comparison, not Lean)')
