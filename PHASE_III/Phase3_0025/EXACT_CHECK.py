#!/usr/bin/env python3
"""Finite rational reference checks only, no claim of Lean or infinite-model proof."""
from fractions import Fraction as F
from itertools import product
import random
rng=random.Random(325)
checks=0
def check(condition):
    global checks
    assert condition
    checks+=1
def E(v):return sum(x*x for x in v)
def J(s,v):return tuple(z for i,t in enumerate(s) for z in (-t*v[2*i+1], t*v[2*i]))
def mask(s,t,v):return tuple(x if s[i//2]!=t[i//2] else F(0) for i,x in enumerate(v))
def sub(v,w):return tuple(x-y for x,y in zip(v,w))
for m in range(1,6):
    S=list(product((-1,1),repeat=m))
    for s in S:
        for t in S:
            v=tuple(F(rng.randint(-9,9),rng.randint(1,9)) for _ in range(2*m))
            z=mask(s,t,v);d=sub(J(s,v),J(t,v))
            check(d==tuple(2*x for x in J(s,z)))
            check(E(d)==4*E(z));check(E(d)<=4*E(v))
            for k in range(m+1):
                if s[:k]==t[:k]:check(E(d)<=4*E(v[2*k:]))
            for k in range(m):
                e=tuple(F(int(i==2*k)) for i in range(2*m))
                check(E(sub(J(s,e),J(t,e)))==(4 if s[k]!=t[k] else 0))
# Moving discrepancy: test exact finite tails with rational geometric coefficients.
for m in range(2,31):
    v=tuple(F(1,2**(i+1)) for i in range(2*m));s=(1,)*m
    before=None
    for k in range(m):
        t=tuple(-1 if i==k else 1 for i in range(m));d=E(sub(J(s,v),J(t,v)))
        check(d==4*(v[2*k]**2+v[2*k+1]**2))
        if before is not None:check(d<before)
        before=d
        e=tuple(F(int(i==2*k)) for i in range(2*m));check(E(sub(J(s,e),J(t,e)))==4)
print(f'PASS {checks} exact rational assertions; finite reference models only; no Lean execution')
