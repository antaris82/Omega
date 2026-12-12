from fractions import Fraction as Q
from itertools import product
import random

count = 0

def check(a, b):
    global count
    assert a == b, (a, b)
    count += 1

def pair(a, b):
    return sum((v*b.get(e, 0) for e,v in a.items()), Q(0))

def sub(a,b):
    return {e:a.get(e,0)-b.get(e,0) for e in a.keys()|b.keys()}

def normal(w, A):
    return {w: Q(-1), **{w+(c,):Q(1) for c in A}}

def radial(A,s,H):
    x={():-s}
    for m in range(1,H+1):
        x.update((w,s**m*(1-s)) for w in product(A,repeat=m))
    return x

rng=random.Random(80)
# Exact infinite pairing by explicit finite coefficients plus analytic tail.
for q in range(2, 14):
    for t in range(q+1, 21):
        r,s=Q(1,q),Q(1,t)
        c=s/r
        dist=r-s
        line=s-s*s/r
        check(dist-line,(r-s)**2/r)
        check(line<dist,True)
        check(c*r,s)
        check(0<c<1,True)
        if t==q+1:
            check(1-c,s)
            check(dist-line,s*s*r)
        z=q*s*s
        cap=s*s+(1-s)**2*z/(1-z)
        check(cap-q*s*s,s*s*(1-q*s)**2/(1-z))
        check(s-cap<line,True)
        # B radial field restricted to A. Exact finite potential truncation
        # compared to the infinite field: discrepancy on the cut layer + tail.
        for H in range(8):
            trunc_energy=s*s+(1-s)**2*sum(z**m for m in range(1,H+1))+z**(H+1)
            cross=s*s+(1-s)**2*sum(z**m for m in range(1,H+1))+(1-s)*z**(H+1)
            err=cap+trunc_energy-2*cross
            check(err,s*s*z**(H+1)+(1-s)**2*z**(H+2)/(1-z))
            check(err>0,True)
            check(err<=z**(H+1),True)
# Non-radial finite variations in actual nested-model edge dictionaries.
for q in range(2,5):
    A=tuple(range(q)); B=tuple(range(q+1)); r,s=Q(1,q),Q(1,q+1)
    a,b=radial(A,r,4),radial(B,s,4)
    d=sub(a,b)
    for m in range(4):
        for w in product(B,repeat=m):
            check(pair(d,normal(w,B)),0)
    for i in range(100):
        y={}
        for _ in range(8):
            w=tuple(rng.choice(B) for _ in range(rng.randrange(4)))
            v=Q(rng.randrange(-7,8),rng.randrange(1,8))
            for e,h in normal(w,B).items():y[e]=y.get(e,Q(0))+v*h
        # Both sides have identical tails beyond depth 4 in the Pythagoras identity.
        cross=pair(d,y)
        check(cross,0)
        # Pairing with B's limit: analytic complement of truncated sum.
        tail=(1-s)**2*sum((q*r*s)**m for m in range(5,5)) # zero finite contribution
        tail=(1-r)*(1-s)*(q*r*s)**5/(1-q*r*s)
        check(pair(a,b)+tail,s)
    check(pair(sub({():Q(-1)},b),normal((),A)),s*(1-s))
print(f'PASS {count} exact rational model assertions; no kernel or total projection claim')
