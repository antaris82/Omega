#!/usr/bin/env python3
"""Exact rational matrix checks; not the infinite Omega carrier or kernel evidence.
Nested orthogonal projections commute even in non-coordinate bases. Separately
exercise genuinely noncommuting, nonnested projections and the detector split.
"""
from fractions import Fraction as F
from itertools import product

def energy(x): return sum(t*t for t in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def mul(A,x): return tuple(sum(a*b for a,b in zip(row,x)) for row in A)
def proj(vs,x):
    out=tuple(F(0) for _ in x)
    for v in vs:
        c=sum(a*b for a,b in zip(v,x))
        out=add(out,tuple(c*a for a in v))
    return out

# Rational orthonormal basis, not the coordinate basis.
u=(F(3,5),F(4,5),F(0));v=(F(-4,5),F(3,5),F(0));w=(F(0),F(0),F(1))
basis=(u,v,w)
assert all(sum(a*b for a,b in zip(a,b))==int(i==j) for i,a in enumerate(basis) for j,b in enumerate(basis))
count=0
for raw in product(range(-2,3),repeat=3):
    x=tuple(map(F,raw)); last=(F(0),)*3; total=F(0)
    for k in range(4):
        cur=proj(basis[:k],x); ring=sub(cur,last);total+=energy(ring)
        assert energy(cur)==total
        assert energy(x)==total+energy(sub(x,cur))
        last=cur;count+=1
    assert total==energy(x)
print(f'PASS {count} exact nested non-coordinate resolution steps (commuting projections)')

# P and Q do not commute. Nesting is deliberately absent.
p=(F(1),F(0));q=(F(3,5),F(4,5));e=(F(1),F(0))
P=lambda x:proj((p,),x)
Q=lambda x:proj((q,),x)
assert P(Q(e))!=Q(P(e))
count=0;bad_middle=bad_pythagoras=bad_rest=0
for raw in product(range(-3,4),repeat=2):
    x=tuple(map(F,raw))
    a=sub(x,Q(x));b=sub(Q(x),P(Q(x)));c=P(Q(x));W=sub(Q(x),P(x))
    assert energy(x)==energy(a)+energy(b)+energy(c)
    bad_middle+=b!=W
    bad_pythagoras+=energy(x)!=energy(W)+energy(sub(x,W))
    bad_rest+=energy(a)+energy(c)!=energy(sub(x,W))
    count+=1
assert bad_middle and bad_pythagoras and bad_rest
print(f'PASS {count} exact noncommuting detector conservation cases')
print(f'EXPECTED COUNTEREXAMPLES without nesting: middle {bad_middle}, window Pythagoras {bad_pythagoras}, window rest {bad_rest}')
