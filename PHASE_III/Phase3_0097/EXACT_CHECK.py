#!/usr/bin/env python3
"""Finite rational model, independent of Lean execution; exact assertions only."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random

assert __debug__
rng = Random(197)
counts = Counter()

def check(group, condition):
    assert condition, group
    counts[group] += 1

def rate(q, w):
    return Q(0) if not w else Q((q-1)*q**(len(w)-1))

def weight(q, w):
    return Q(1, q**len(w))

def step(k, r, z):
    x, p = z
    d = 1+k*k*r
    a, b = (1-k*k*r)/d, 2*k/d
    return a*x+b*p, a*p-r*b*x

def core_step(q, k, z):
    return {w: step(k, rate(q,w), v) if w else v for w,v in z.items()}

def evolve(q,k,m,z):
    if m < 0: k,m=-k,-m
    for _ in range(m): z=core_step(q,k,z)
    return z

def energy(q,z):
    return sum(weight(q,w)*(p*p+rate(q,w)*x*x) for w,(x,p) in z.items())

def diff(a,b):
    return {w:(v[0]-b[w][0],v[1]-b[w][1]) for w,v in a.items()}

def masked(z, keep):
    return {w:v if keep(w) else (Q(0),Q(0)) for w,v in z.items()}

def aug(q,z):
    return energy(q,z)+z[()][0]**2

def form(q,z):
    return energy(q,z)+sum(weight(q,w)*x*x for w,(x,p) in z.items())

def moment(q,z,order):
    return sum(weight(q,w)*rate(q,w)**order*(p*p+rate(q,w)*x*x) for w,(x,p) in z.items())

def dot(q,a,b):
    return sum(weight(q,w)*(a[w][1]*b[w][1]+rate(q,w)*a[w][0]*b[w][0]) for w in a)

def draw(q,N):
    return {w:(Q(rng.randrange(-3,4),rng.randrange(1,5)),Q(rng.randrange(-3,4),rng.randrange(1,5)))
            for n in range(N+1) for w in product(range(q),repeat=n)}

for q in range(2,6):
    for N in range(4):
        for trial in range(8):
            z=draw(q,N); y=draw(q,N); k=Q(rng.randrange(-4,5),rng.randrange(1,6)); l=Q(rng.randrange(-4,5),rng.randrange(1,6))
            m,n=rng.randrange(0,5),rng.randrange(0,5)
            a=evolve(q,k,m,z); b=evolve(q,l,n,z)
            check('actual_core_iteration',evolve(q,k,m+n,z)==evolve(q,k,m,evolve(q,k,n,z)))
            check('actual_core_energy',energy(q,a)==energy(q,z))
            check('actual_core_energy',aug(q,a)==aug(q,z))
            check('actual_core_reversibility',evolve(q,-k,m,a)==z)
            check('actual_core_distance',energy(q,diff(a,evolve(q,k,m,y)))==energy(q,diff(z,y)))
            check('actual_core_distance',aug(q,diff(a,evolve(q,k,m,y)))==aug(q,diff(z,y)))
            check('frozen_constant',a[()]==z[()] and b[()]==z[()])
            check('form_equivalence',aug(q,z)<=form(q,z)<=2*aug(q,z))
            gauge={w:(Q(7),Q(0)) if not w else (Q(0),Q(0)) for w in z}
            check('constant_position_radical',dot(q,gauge,z)==0 and energy(q,gauge)==0 and aug(q,gauge)==49)
            for H in range(N+1):
                keep=lambda w:len(w)<=H
                rest=energy(q,masked(z,lambda w:not keep(w)))
                timed=energy(q,masked(diff(b,a),keep))
                check('actual_masked_budget',energy(q,diff(b,masked(a,keep)))==rest+timed)
                check('actual_full_budget',energy(q,diff(b,a))<=4*rest+timed)
                check('actual_masked_budget',aug(q,diff(b,masked(a,keep)))==rest+timed)
            # Equal physical/model time, rational dyadic refinements; q>=2, root frozen.
            k=Q(rng.randrange(-3,4),rng.randrange(1,7)); m=rng.randrange(0,5); j=rng.randrange(0,4)
            a=evolve(q,k,m,z); b=evolve(q,k/2**j,m*2**j,z)
            T=2*m*abs(k)
            bound=T*T*k**4*Q(1,9)*(1-Q(1,4**j))**2*moment(q,z,3)
            check('global_dyadic_budget',energy(q,diff(a,b))<=bound)
            check('global_dyadic_budget',aug(q,diff(a,b))<=bound)
            check('time_modulus',aug(q,diff(a,z))<=T*T*moment(q,z,1))
            H=rng.randrange(0,N+1); keep=lambda w:len(w)<=H
            rest=energy(q,masked(z,lambda w:not keep(w)))
            retained=masked(z,keep)
            finite_bound=T*T*k**4*Q(1,9)*(1-Q(1,4**j))**2*moment(q,retained,3)
            check('joint_dyadic_budget',aug(q,diff(a,masked(b,keep)))<=rest+finite_bound)
            check('joint_dyadic_budget',aug(q,diff(a,b))<=4*rest+finite_bound)

# Unary arity is not covered by the positive spectral gap. Non-root positions
# drift at zero rate while the constant coordinate is still frozen.
z={(): (Q(2),Q(3)),(0,):(Q(5),Q(1))}
a=core_step(1,Q(1),z)
check('negative_controls',a[(0,)]==(Q(7),Q(1)) and a[()]==z[()])
check('negative_controls',energy(1,a)==energy(1,z) and form(1,a)!=form(1,z))
check('negative_controls',aug(1,{():(Q(0),Q(0)),(0,):(Q(1),Q(0))})==0)
# Sharp supremum 4 for one step versus two half steps: grows towards 4.
for q in (2,3,4,5):
    prev=Q(0)
    for depth in (2,4,8,16,24):
        r=Q((q-1)*q**depth); k=Q(1); z=(Q(0),Q(1))
        a=step(k,r,z); b=step(k/2,r,step(k/2,r,z))
        f=(a[1]-b[1])**2+r*(a[0]-b[0])**2
        closed=4*r**3/((1+r)*(4+r)**2)
        check('sharp_tail_factor',f==closed and prev<f<4); prev=f
    check('sharp_tail_factor',prev>Q(399,100))
for group, n in sorted(counts.items()): print(f'{group}: {n} PASS')
print(f'TOTAL: {sum(counts.values())} PASS; finite exact model, not Lean execution')
