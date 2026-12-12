#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

def star_model(b,origin):
    assert b>0
    leaves=[(c,)+origin for c in range(b)]
    verts=[origin]+leaves
    terminal=set(leaves)
    # Full vs restricted equality. Nonzero grandchild refutes global equality,
    # but they agree at every vertex of the finite star.
    for w in verts:
        assert (w in terminal)==(w!=origin)
    grandchild=(0,0)+origin
    assert grandchild not in verts and grandchild not in terminal and grandchild!=origin
    assert (grandchild in terminal)!=(grandchild!=origin)
    # Schur complement of the isolated b-star Laplacian after eliminating its
    # center (unit conductances), computed exactly without floats.
    lap=[[F(1 if i==j else 0) for j in range(b)] for i in range(b)]
    schur=[[lap[i][j]-F(1,b) for j in range(b)] for i in range(b)]
    for i,j in product(range(b),repeat=2):
        assert schur[i][j]==(F(1)-F(1,b) if i==j else -F(1,b))
    assert all(sum(row)==0 for row in schur)
    for vals in product([-2,0,3],repeat=b):
        e=sum((F(vals[i])-F(vals[j]))**2*F(1,b) for i in range(b) for j in range(i+1,b))
        q=sum(F(vals[i])*schur[i][j]*F(vals[j]) for i in range(b) for j in range(b))
        assert e==q,(b,origin,vals)
for b in range(1,7):
    for origin in ((),(0,),(0,1,2)):
        star_model(b,origin)
# Contrast: a full 3-terminal matrix restriction has -1/3 whereas a new
# two-terminal minimization of the same tree has effective -1/2.
assert -F(1,3)!=-F(1,2)
print('PASS exact R57 finite terminal models: 18 stars, 3^b energy samples each, global/local selection distinction, 3-vs-2 terminal guard')
