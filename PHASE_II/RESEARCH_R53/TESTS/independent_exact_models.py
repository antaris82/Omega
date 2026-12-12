#!/usr/bin/env python3
"""Independent exact calculations, not Lean proofs. No numpy or mathlib."""
from fractions import Fraction as Q
from itertools import product

def dot(x,y): return sum((a*b for a,b in zip(x,y)),Q(0))
def five(a):return (sum(a,Q(0)),*a)
def cox(a):return (-sum(a,Q(0)),a[0],a[1],a[2])
def signed(x):return (-x[4],-x[0],x[1],x[2],x[3])
def gram(a,b):return dot(a,b)+sum(a,Q(0))*sum(b,Q(0))
def matmul(A,B):return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*B)] for row in A]
def trans(A):return [list(x) for x in zip(*A)]
def unit(n,j):return tuple(Q(int(i==j)) for i in range(n))
B=[list(five(unit(4,i))) for i in range(4)]
B=trans(B)
R=[list(signed(unit(5,j))) for j in range(5)];R=trans(R)
C=trans([list(cox(unit(4,j))) for j in range(4)])
I=lambda n:[[Q(int(i==j)) for j in range(n)] for i in range(n)]
G=[[Q(1)+Q(int(i==j)) for j in range(4)] for i in range(4)]
assert matmul(R,B)==matmul(B,C)
assert matmul(trans(B),B)==G
assert matmul(trans(R),R)==I(5)
assert matmul(trans(C),matmul(G,C))==G
P=I(5)
for i in range(5):P=matmul(P,R)
assert P==I(5)
P=I(4)
for i in range(5):P=matmul(P,C)
assert P==I(4)
v=(Q(1),Q(-1),Q(-1),Q(-1),Q(-1))
assert signed(v)==v and all(dot(v,col)==0 for col in zip(*B))
for a in product([-2,-1,0,1,2],repeat=4):
 a=tuple(map(Q,a))
 assert signed(five(a))==five(cox(a))
 assert dot(five(a),five(a))==gram(a,a)
 assert all(dot(five(a),five(tuple(map(Q,b))))==gram(a,tuple(map(Q,b))) for b in [(-1,1,0,2),(2,-1,1,0)])
# An ambient orthogonal lift on N>=5 independent edges, with unchanged tail.
for n in [5,8,17]:
 for j in range(n):
  x=unit(n,j)
  f=lambda x: (*signed(x[:5]),*x[5:])
  y=x
  for i in range(5):y=f(y)
  assert y==x and dot(f(x),f(x))==dot(x,x)
assert signed(unit(5,0))!=unit(5,0)
# The abstract C10 -> C5 split is exact; source-level identification is a separate Lean proof.
for x in range(10):
 for y in range(10):
  assert ((x+y)%10)%5 == (x%5+y%5)%5
 assert (6*(x%5))%10%5==x%5
assert {x for x in range(10) if x%5==0}=={0,5}
print('PASS exact matrices: Gram B^T B=I+J, R B=B C, R^5=C^5=I, R^T R=I, fixed vector, 625 rational tuples, ambient 5/8/17-dimensional extensions, C10->C5 kernel and section')
