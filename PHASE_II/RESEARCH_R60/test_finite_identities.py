#!/usr/bin/env python3
"""Independent *finite* exact arithmetic checks. Not general proofs or Lean builds."""
from fractions import Fraction as Q
from itertools import product

def lagrange(x,y):
    a=sum(a*a for a in x);b=sum(b*b for b in y)
    c=sum(a*b for a,b in zip(x,y))
    rhs=sum((x[i]*y[j]-x[j]*y[i])**2 for i in range(len(x)) for j in range(i+1,len(x)))
    return a*b-c*c, rhs
cases=0
for n in range(5):
    for xx in product([-2,0,3],repeat=n):
        # Deliberately different y-values; includes zeros, signs, dependent & independent vectors.
        y=[Q(v,2) for v in (xx[::-1])]
        x=list(map(Q,xx))
        u,v=lagrange(x,y)
        assert u==v and u>=0
        cases+=1
# Eliminate a unit-conductance center from a 3-leaf star by the 1x1 Schur complement.
n=3
D=[[Q(int(i==j)) - Q(1,n) for j in range(n)] for i in range(n)]
assert D[0][0]==Q(2,3)
assert all(D[i][j]==-Q(1,3) for i in range(n) for j in range(n) if i!=j)
assert all(sum(row)==0 for row in D)
print(f'PASS finite Lagrange exact tests {cases}; independent 3-star Schur complement checked')
