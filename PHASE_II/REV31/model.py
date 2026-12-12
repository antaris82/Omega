#!/usr/bin/env python3
"""Independent finite exact tests for Rev31: not a Lean kernel check.

Exhaustion in a finite edge universe, exact rational costs and first true search.
The test deliberately uses a brute-force reference rather than the candidate
Lean search implementation. It cannot test constructive logical strength.
"""
from fractions import Fraction
from itertools import combinations
from random import Random
R=Random(310753)
COUNT=0
for width in range(0,14):
    for _ in range(25):
        costs=[Fraction(R.randint(0,8),2**R.randint(0,5))**2 for _ in range(width)]
        exhaustive=[sum(costs[:i],Fraction(0)) for i in range(width+1)]
        M=sum(costs,Fraction(0))
        for k in range(7):
            eps=Fraction(1,2**k)
            picks=[i for i in range(width+1) if all(x<=exhaustive[i]+eps for x in exhaustive)]
            assert picks
            m=min(picks)
            assert m==next(i for i,x in enumerate(exhaustive) if M-x<=eps)
            # An arbitrary finite probe in the exterior is <= the total exterior.
            outside=list(range(m,width))
            for _ in range(5):
                sample=[i for i in outside if R.choice([False,True])]
                assert sum((costs[i] for i in sample),Fraction(0))<=eps
                COUNT+=1
# General pointwise decided relation: totality and least witness.
for k in range(160):
    witnesses={n for n in range(45) if R.randrange(7)==0}
    if not witnesses:witnesses.add(R.randrange(45))
    m=next(n for n in range(45) if n in witnesses)
    assert m==min(witnesses)
    COUNT+=1
print('REV31 FINITE EXACT MODEL PASS:',COUNT,'probes')
