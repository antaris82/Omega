#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import combinations
import json

# Independent exact rank test of the fixed-pivot exterior-coordinate equations.
# Unknowns: values B(e_i-e_0,e_j-e_0)_h for 1 <= i < j < b.
def rank_for(b):
    pairs=list(combinations(range(1,b),2))
    index={(i,j,h):k for k,(i,j,h) in enumerate((i,j,h) for i,j in pairs for h in range(b))}
    pivot={}; rows=0
    for a,c in combinations(range(b),2):
        p=list(range(b));p[a],p[c]=p[c],p[a]
        for i,j in pairs:
            v={k:int(k==p[i])-int(k==p[0]) for k in range(1,b)}
            w={k:int(k==p[j])-int(k==p[0]) for k in range(1,b)}
            for h in range(b):
                row={index[k,l,h]:Q(v[k]*w[l]-v[l]*w[k]) for k,l in pairs if v[k]*w[l]-v[l]*w[k]}
                z=index[i,j,p[h]];row[z]=row.get(z,Q(0))-1
                row={k:v for k,v in row.items() if v};rows+=1
                while row:
                    k=min(row);f=row[k]
                    if k not in pivot:
                        pivot[k]={i:v/f for i,v in row.items()};break
                    for col,pv in pivot[k].items():
                        t=row.get(col,Q(0))-f*pv
                        if t: row[col]=t
                        elif col in row:del row[col]
    assert len(pivot)==len(index)
    return dict(arity=b,unknowns=len(index),equations=rows,rank=len(pivot))

report=[rank_for(b) for b in range(8)]
# Characteristic-2 counterexample: dot(x,y)*(1,1,1,1) on the even-sum subspace.
V=[[(n>>k)&1 for k in range(4)] for n in range(16) if n.bit_count()%2==0]
assert all(sum(xi*xi for xi in x)%2==0 for x in V)
assert sum(x*y for x,y in zip([1,1,0,0],[1,0,1,0]))%2==1
print(json.dumps(dict(cases=report, characteristic_two_counterexample=True)))
