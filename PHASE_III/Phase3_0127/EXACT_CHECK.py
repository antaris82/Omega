#!/usr/bin/env python3
"""Finite exact controls for the real pairing identity and its sharp threshold."""
from itertools import permutations, product

def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return tuple(-a for a in x)
def norm2(x):return dot(x,x)
def J(x):return (-x[1],x[0],-x[3],x[2])
checks=0;kernel_cases=0;sharp=0
# Signed permutation isometries on R^4; all 384 such matrices.
# Integral coordinate vectors and additional two-coordinate probes avoid floating point.
vs=[v for v in product((-1,0,1),repeat=4) if any(v)]
for p in permutations(range(4)):
    for s in product((-1,1),repeat=4):
        def W(x):return tuple(s[i]*x[p[i]] for i in range(4))
        def WT(x):return tuple(s[p.index(i)]*x[p.index(i)] for i in range(4))
        for x in vs:
            y=J(x);assert norm2(y)==norm2(x) and J(y)==neg(x)
            if W(x)!=WT(x):continue
            kernel_cases+=1
            e1=norm2(add(W(x),neg(y)));e2=norm2(add(W(y),x))
            assert e1+e2==4*norm2(x)
            assert max(e1,e2)>=2*norm2(x)
            sharp+=e1==e2==2*norm2(x);checks+=2
assert kernel_cases>0 and sharp>0
print(f'PASS {checks} exact real error-identity controls; {kernel_cases} kernel witnesses; {sharp} equality cases. No kernel or infinite-carrier claim.')
