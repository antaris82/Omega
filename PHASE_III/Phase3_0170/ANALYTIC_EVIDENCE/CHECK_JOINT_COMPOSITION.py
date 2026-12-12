"""Exact coordinate checks of the derived layer/defect relations, not a new Omega solver."""
from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(170)

def pair(x,y):
    return sum((v*y.get(k,0) for k,v in x.items()), Q(0))
def add(x,y):
    return {k:x.get(k,0)+y.get(k,0) for k in x.keys()|y.keys() if x.get(k,0)+y.get(k,0)}
def scale(a,x):
    return {k:a*v for k,v in x.items() if a*v}
def basis(j,n): return {(j,n):Q(1)}
def swap(x,n):
    d=add(basis(0,n),scale(-1,basis(1,n)))
    return add(x,scale(-pair(d,x),d))
def gate(x): return swap(swap(x,1),2)
def move(x): return {(j+2,n):v for (j,n),v in x.items()}
def step(x): return move(gate(x))
def ptr(x,label): return sum((a*a for (j,n),a in x.items() if j>=3 and j%2==1 and n==label),Q(0))

def joint(a,b,x):
    return {(i,n):c*v for i,c in enumerate((a,b)) for n,v in x.items() if c*v}

for _ in range(120):
    x={n:Q(rng.randrange(-7,8),rng.randrange(1,8)) for n in range(4)}
    y={n:Q(rng.randrange(-7,8),rng.randrange(1,8)) for n in range(4)}
    a,b,c,d=[Q(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(4)]
    assert pair(joint(a,b,x),joint(c,d,y))==(a*c+b*d)*pair(x,y)
    X={(j,n):Q(rng.randrange(-7,8),rng.randrange(1,8)) for j,n in product(range(-2,5),range(4))}
    Y={(j,n):Q(rng.randrange(-7,8),rng.randrange(1,8)) for j,n in product(range(-2,5),range(4))}
    assert pair(gate(X),gate(Y))==pair(X,Y)
    assert gate(gate(X))=={k:v for k,v in X.items() if v}
    assert pair(step(X),step(Y))==pair(X,Y)
print('PASS: 120 exact product-Gram, gate-isometry, involution and fixed-step comparisons.')

for n in range(4):
    x=basis(0,n)
    assert ptr(x,1)==ptr(x,2)==0
    for k in range(1,51):
        x=step(x)
        assert x==basis(2*k+int(n in (1,2)),n)
        assert (ptr(x,1),ptr(x,2))==(Q(n==1),Q(n==2))
print('PASS: 200 fixed-step record checks (reference, two selected labels, nuisance).')

x=add(scale(Q(3,5),basis(0,0)),scale(Q(4,5),basis(0,1)))
y=gate(x)
assert y=={(0,0):Q(3,5),(1,1):Q(4,5)}
assert pair(x,x)==pair(y,y)==1
assert y[(0,0)]*y[(1,1)]==Q(12,25)
print('PASS: normalized non-product output, determinant 12/25, pointer weights 9/25 and 16/25.')

# Parent-minus-child orientation of the native unit edge; centered root coefficients.
for p in range(2,65):
    ap=Q(p-1,p)
    for r in range(2,p+1):
        ar=Q(r-1,r)
        # One common selected child; both other labels have negative centered coefficients.
        gram=(1+Q(1,p-1))*sum((Q(i==0)-Q(1,p))*(Q(i==0)-Q(1,r)) for i in range(r))
        assert ap*ar*gram==ar*ar
    assert -ap*1==-(1-Q(1,p))
print('PASS: centered gradient orientation and 2016 nested weighted Gram checks.')
assert 1+Q(7,18)+Q(6,7)<=Q(9,4)
assert (Q(9,4)+Q(17,7))**2<=22
assert 2*(2*6+22+1)==70
print('PASS: rational constant arithmetic for the prior conditional tail-70 estimate.')
