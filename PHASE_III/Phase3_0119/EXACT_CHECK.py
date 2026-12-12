"""Exact rational controls for the new analytic claims, not Lean proofs."""
from fractions import Fraction as F
from itertools import product
import random
count = 0

def check(x):
    global count
    assert x
    count += 1

def inner(x,y):
    return sum(a*y.get(k,0) for k,a in x.items())

def move(x,k):
    return {(z+k,w,c): a for (z,w,c),a in x.items()}

# Orbit packets outside any finite word's common anchor; compare squared norms
# without computing the square root normalization.
for sign, k, m in product((-1,1),(-7,-3,-1,1,3,7),range(1,151)):
    z0 = -1000-m*abs(k)
    x = {(z0+j*k,(1,0),0):F((-sign)**j) for j in range(m)}
    tx=move(x,k)
    check(inner(x,x)==m)
    check(inner(tx,tx)==m)
    check(inner(tx,x)==-sign*(m-1))
    check(F(inner(tx,tx)+inner(x,x)-2*sign*inner(tx,x),m)==4-F(2,m))
    check(all(z < -100 for z,_,_ in x))

# Classical cross-coherence remains visible to a translation-invariant probe.
for k in [-7,-2,-1,1,2,7]:
    u={(0,(1,),0):F(1)}
    v=move(u,k)
    def read_A(x,y):
        return (inner(x,move(y,k))+inner(x,move(y,-k)))/2
    for n in range(-40,41):
        un=move(u,n*k); vn=move(v,n*k)
        check(inner(un,vn)==0)
        check(read_A(un,vn)==F(1,2))
        check(read_A(vn,un)==F(1,2))
        check(read_A(un,un)==read_A(vn,vn)==0)

# The actual coordinate rule uses a pullback and the opposite pushforward.
rng=random.Random(119)
for i in range(1000):
    t=rng.randint(-40,40)
    x={(rng.randint(-8,8),(rng.randrange(1,4),rng.randrange(4)),rng.randrange(4)):F(rng.randint(-15,15),rng.randint(1,15)) for j in range(12)}
    tx=move(x,-t)
    check(move(tx,t)==x)
    check(inner(tx,tx)==inner(x,x))
    for (z,w,c) in tx:
        check(tx[z,w,c]==x[z+t,w,c])

# Exact rational rotations on disjoint outgoing edge pairs: many local,
# translation-equivariant, energy-preserving updates exist, not one selected.
def rot(x,a,b):
    out=dict(x)
    for z,w in {(z,w) for z,w,c in x}:
        u=x.get((z,w,0),F(0)); v=x.get((z,w,1),F(0))
        out[z,w,0]=a*u-b*v;out[z,w,1]=b*u+a*v
    return {e:x for e,x in out.items() if x}
for i in range(500):
    r=F(rng.randint(1,15),rng.randint(1,20)); a=(1-r*r)/(1+r*r); b=2*r/(1+r*r)
    x={(z,(1,w),c):F(rng.randint(1,10),rng.randint(1,8)) for z,w,c in product(range(-2,3),range(2),range(3))}
    y=rot(x,a,b)
    check(a*a+b*b==1)
    check(y!=x)
    check(inner(y,y)==inner(x,x))
    check(rot(y,a,-b)==x)
    check(rot(move(x,4),a,b)==move(y,4))
    check({(z,w) for z,w,c in y}<={(z,w) for z,w,c in x})

print(f'PASS: {count} exact rational/integer controls; sampled identities, not universal proofs')
