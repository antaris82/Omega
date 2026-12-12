#!/usr/bin/env python3
"""Exact finite rational counterchecks of R116 geometry; not a Lean proof."""
from fractions import Fraction
from itertools import product

checks=0
nonadditive=False
cancelled=False

def vertices(q,depth):
    return [tuple(t) for d in range(depth+1) for t in product(range(q),repeat=d)]

def value(move,node,children):
    centre,amp=move
    if tuple(node[:len(centre)]) != centre:
        return Fraction(0)
    if len(node)==len(centre):
        return amp
    return Fraction(0) if node[len(centre)] in children else amp

def gradients(move,children):
    centre,amount=move
    p = ('outside',) if not centre else centre[:-1]
    edges={(p,centre): -amount}
    for c in children:
        edges[(centre,centre+(c,))] = amount
    return edges

for q in range(1,5):
    children=range(q)
    vs=vertices(q,3)
    raypts=vertices(q,5)
    for centre in vs:
        for a in [-2,-1,0,1,2]:
            move=(centre,Fraction(a))
            for x in raypts:
                assert value(move,x,children) == (Fraction(a) if x==centre else 0)
                checks+=1
    candidate_centers=vs[:min(len(vs),14)]
    for c1,c2 in product(candidate_centers,repeat=2):
        for a,b in product([-2,-1,0,1,2],repeat=2):
            moves=[(c1,Fraction(a)),(c2,Fraction(b))]
            # All selected-tree potentials vanish after maximum move depth.
            for x in raypts:
                if len(x)>max(len(c1),len(c2)):
                    assert sum((value(m,x,children) for m in moves), Fraction(0)) == 0
                    checks+=1
            drops={}
            e_single=[]
            for m in moves:
                d=gradients(m,children)
                e_single.append(sum((x*x for x in d.values()), Fraction(0)))
                for e,delta in d.items(): drops[e]=drops.get(e,Fraction(0))+delta
            E=sum((x*x for x in drops.values()),Fraction(0))
            # Due to its zero outside anchor, zero energy iff total potential is zero.
            Vcenter={v:sum((value(m,v,children) for m in moves),Fraction(0)) for v in set((c1,c2))}
            assert (E==0) == all(v==0 for v in Vcenter.values())
            checks+=1
            if E != sum(e_single): nonadditive=True
            if (a,b)!=(0,0) and E==0: cancelled=True
assert nonadditive and cancelled
print(f'PASS R116 EXACT finite-rational checks={checks}; overlapping-energy nonadditivity witnessed; '
      'nonunique move parameters with zero total potential witnessed')
