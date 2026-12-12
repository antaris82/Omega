#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product

# Independent finite coordinate model; not a test of the infinite Omega carrier.
def energy(x):
    return sum((a*a for a in x), F(0))

def project(x, mask):
    return tuple(a if m else F(0) for a,m in zip(x,mask))

def sub(x,y):
    return tuple(a-b for a,b in zip(x,y))

# For each coordinate, choose one of five orthogonal regions of a' <= a <= d <= d'.
# A rational orthogonal change of coordinates mixes the first two axes.
checks=0
for cells in product(range(5), repeat=4):
    masks=[tuple(c<=j for c in cells) for j in range(4)]
    inner0,inner,outer,outer1=masks
    for raw in product((-1,0,1), repeat=4):
        x=tuple(map(F,raw))
        x=(F(3,5)*x[0]-F(4,5)*x[1],F(4,5)*x[0]+F(3,5)*x[1],x[2],x[3])
        u=sub(project(x,outer),project(x,inner))
        v=sub(project(x,outer1),project(x,inner0))
        ring=sub(v,u)
        rest=sub(x,u)
        assert energy(v)==energy(u)+energy(ring)
        assert energy(x)==energy(u)+energy(rest)
        k1=sub(x,project(x,outer))
        k2=sub(project(x,outer),project(project(x,outer),inner))
        k3=project(project(x,outer),inner)
        assert k2==u
        assert energy(k1)+energy(k3)==energy(rest)
        if energy(x):
            p=energy(u)/energy(x); r=energy(rest)/energy(x)
            assert 0<=p<=1 and p+r==1
        checks+=1
print(f'PASS {checks} exact finite nested-window, energy and detector cases; coordinate model only')
