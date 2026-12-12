#!/usr/bin/env python3
"""Exact rational incidence tests on two adjacent primitive stars.
Not a Lean test and not a proof of the infinite-tree claim.
"""
from fractions import Fraction as Q
from itertools import product
# Edges (parent, child); all primitive conductances exactly 1.
edges = [('P','A'), ('A','B'), ('A','C'), ('B','D'), ('B','E')]
checks=0
for x,y,z,t,s in product(range(-4,5),repeat=5):
    a,b,c,t,s=map(Q,(x,y,z,t,s))
    # Impose Kirchhoff at A and B by construction, without assuming the answer.
    drops={'P,A':a+b, 'A,B':a, 'A,C':b, 'B,D':c, 'B,E':a-c}
    U={'P':Q(0)}
    for parent,child in edges:
        U[child]=U[parent]-drops[f'{parent},{child}']
    d={f'{p},{q}':U[p]-U[q] for p,q in edges}
    assert d['P,A'] == d['A,B']+d['A,C']
    assert d['A,B'] == d['B,D']+d['B,E']
    WA={'P,A':-t,'A,B':t,'A,C':t,'B,D':Q(0),'B,E':Q(0)}
    WB={'P,A':Q(0),'A,B':-s,'A,C':Q(0),'B,D':s,'B,E':s}
    W={e:WA[e]+WB[e] for e in d}
    cross=lambda X,Y:sum((X[e]*Y[e] for e in d),Q(0))
    energy=lambda X:cross(X,X)
    assert cross(d,WA)==0 and cross(d,WB)==0 and cross(d,W)==0
    assert energy(W) == 3*t*t+3*s*s-2*t*s
    UW={e:d[e]+W[e] for e in d}
    assert energy(UW)==energy(d)+energy(W)
    assert energy(W)>=0
    checks += 1
print('R115 exact rational adjacent-star checks:',checks,'PASS')
print('Explicit counterexample to additive energies: t=s=1 gives E(WA+WB)=4, E(WA)+E(WB)=6')
