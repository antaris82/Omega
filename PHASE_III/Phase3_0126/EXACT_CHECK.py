#!/usr/bin/env python3
"""Independent exact finite controls; not a Lean or infinite-carrier proof."""
from itertools import product
from fractions import Fraction as Q
from pathlib import Path
import hashlib, json, zipfile, re

units = list(product((0, 1), repeat=3))
def mul(q,r):
    a,b,c=q; d,e,f=r
    return a^d,b^e,c^f^(b&d)^(a&d)^(b&e)
def ham(q,r):
    a,b,c,d=q; e,f,g,h=r
    return a*e-b*f-c*g-d*h,a*f+b*e+c*h-d*g,a*g-b*h+c*e+d*f,a*h+b*g-c*f+d*e
def conj(q): return q[0],-q[1],-q[2],-q[3]
def lift(q):
    a,b,c=q
    x=ham((0,1,0,0) if a else (1,0,0,0),(0,0,0,1) if b else (1,0,0,0))
    return tuple((-1)**c*t for t in x)
def act(q,x):
    a,b,_=q
    return x[0],(-1)**b*x[1],(-1)**(a^b)*x[2],(-1)**a*x[3]
count=0
for q,r in product(units,repeat=2):
    assert lift(mul(q,r))==ham(lift(q),lift(r));count+=1
for q,r,s in product(units,repeat=3):
    assert mul(mul(q,r),s)==mul(q,mul(r,s));count+=1
for q in units:
    assert ham(lift(q),conj(lift(q)))==(1,0,0,0);count+=1
    for k in range(4):
        x=tuple(Q(i==k) for i in range(4))
        assert ham(ham(lift(q),x),conj(lift(q)))==act(q,x);count+=1
        for r in units:
            assert act(q,act(r,x))==act(mul(q,r),x);count+=1
assert len(set(map(lift,units)))==8
assert len({tuple(act(q,tuple(range(1,5)))) for q in units})==4
# Orientation reversal: i*k = -j; k*i = j.
assert ham(lift((1,0,0)),lift((0,1,0)))==(0,0,-1,0)
assert ham(lift((0,1,0)),lift((1,0,0)))==(0,0,1,0)
print(f'PASS {count} exact spin product/action/associativity controls; 4 additional cardinality/orientation checks')
# Exact finite diagonal model of differences of nested projections, with the
# shift taken on finitely supported sequences on Z, not on a cyclic truncation.
def P(z,x):return {j:v for j,v in x.items() if j>=z and v}
def D(x,y):return {j:x.get(j,0)-y.get(j,0) for j in x.keys()|y.keys() if x.get(j,0)!=y.get(j,0)}
def I(z,x):return D(P(z,x),P(z+1,x))
def T(t,x):return {j+t:v for j,v in x.items()}
def B(x,y):return sum(v*y.get(j,0) for j,v in x.items())
x={j:Q(j*j+1,j*j+2) for j in range(-5,6)}
y={j:Q(j+2,j*j+3) for j in range(-4,7) if j!=-2}
checks=0
for z in range(-7,8):
    assert I(z,I(z,x))==I(z,x); checks+=1
    assert B(I(z,x),y)==B(x,I(z,y)); checks+=1
    for w in range(-7,8):
        if w!=z:assert B(I(z,x),I(w,y))==0;checks+=1
    for t in range(-4,5):
        assert T(t,I(z,x))==I(z+t,T(t,x));checks+=1
print(f'PASS {checks} exact nested increment controls (finite-support model only)')
# A fixed finite dimension cannot contain a proper isometric image of itself.
# Global density is not implied by translated selected-cone density: omitted
# high-label directions are an explicit nonzero orthogonal complement.
assert B({9:1},{j:1 for j in range(4)})==0
print('PASS omitted direction negative control; no global density inference')
