#!/usr/bin/env python3
"""Exact rational comparison checks; not a Lean proof or an Omega realization."""
from fractions import Fraction as F
from itertools import product, combinations
if not __debug__: raise RuntimeError('Assertions required')
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def mat(rows):return tuple(tuple(F(x) for x in row) for row in rows)
def I(n):return mat([[int(i==j) for j in range(n)] for i in range(n)])
def add(a,b):return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def mul(a,b):return tuple(tuple(sum(x*y for x,y in zip(r,c)) for c in zip(*b)) for r in a)
def sc(k,a):return tuple(tuple(k*x for x in r) for r in a)
def tr(a):return sum(a[i][i] for i in range(len(a)))
def powm(a,n):
 b=I(len(a))
 for _ in range(n):b=mul(b,a)
 return b
def sub(a,b):return add(a,sc(-1,b))
def reflect(a):return sub(sc(2,a),I(len(a)))
def pinch(p,x):
 q=sub(I(len(p)),p)
 return add(mul(mul(p,x),p),mul(mul(q,x),q))
def rankcols(cols):
 basis={}
 for c in cols:
  x=list(c)
  for i,y in sorted(basis.items()):
   t=x[i];x=[a-t*b for a,b in zip(x,y)]
  if any(x):
   i=next(i for i,v in enumerate(x) if v);t=x[i];basis[i]=[a/t for a in x]
 return len(basis)
# Actual binary/senary plane in Dot's oblique basis, Gram diag(1,3/16).
P=mat([[1,0],[0,0]]); Q=mat([[F(1,4),F(3,16)],[1,F(3,4)]])
G=mat([[1,0],[0,F(3,16)]])
for A in (P,Q):
 check(mul(A,A)==A);check(mul(G,A)==mul(tuple(zip(*A)),G))
RP,RQ=reflect(P),reflect(Q);U=mul(RP,RQ)
check(powm(U,3)==I(2));check(U!=I(2));check(mul(mul(P,U),P)==sc(F(-1,2),P))
check(mul(mul(P,powm(U,3)),P)==P)
check(powm(mul(mul(P,U),P),3)==sc(F(-1,8),P))
check(F(-1,8)**2==F(1,64))
for j in range(32):check(U[0][1]*U[1][1]**j*U[1][0]==F(-3,4)*F(-1,2)**j)
for n in range(1,31):
 # memory recurrence for x0=1,y0=0
 x=[powm(U,k)[0][0] for k in range(n+1)]
 check(x[n]==F(-1,2)*x[n-1]+sum(F(-3,4)*F(-1,2)**(n-2-k)*x[k] for k in range(n-1)))
# Exact phase-flip average and repeated pinching (a selected coarse-graining, not a primitive trajectory).
X=P
for n in range(33):
 check(X==mat([[(1+F(1,4)**n)/2,0],[0,(1-F(1,4)**n)/2]]))
 for A in (P,Q):check(pinch(A,X)==sc(F(1,2),add(X,mul(mul(reflect(A),X),reflect(A)))))
 X=pinch(P,pinch(Q,X))
# Finite alphabet interaction span: rank-one rational projection examples in a larger space.
def outer(v):return tuple(tuple(x*y/sum(t*t for t in v) for y in v) for x in v)
def mv(A,v):return tuple(sum(x*y for x,y in zip(r,v)) for r in A)
for m in range(1,5):
 for trial in range(1,10):
  ps=[outer(tuple(F(((i+1)*(j+2)*trial+j*j+3*i)%13-6) for j in range(5))) for i in range(m)]
  ds=[]
  for a,b in combinations(ps,2):
   c=sub(mul(a,b),mul(b,a));check(rankcols(zip(*c))<=2);ds+=list(zip(*c))
  sortedcols=[]
  for bits in product((0,1),repeat=m):
   A=I(5)
   for bit,P0 in zip(bits,ps):
    if bit:A=mul(A,P0)
   sortedcols += [mv(A,v) for v in ds]
  r=rankcols(sortedcols);check(r<=2**m*m*(m-1));check(rankcols(sortedcols+[mv(A,v) for A in ps for v in sortedcols])==r)
print(f'PASS {checks} exact rational checks: primitive recurrence, memory feedback, phase-flip averaging, repeated pinching, finite alphabet span examples')
