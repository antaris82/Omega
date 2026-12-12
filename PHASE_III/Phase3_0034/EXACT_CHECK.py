#!/usr/bin/env python3
from fractions import Fraction as F
from random import Random
from itertools import product
R=Random(340034); count=0

def check(p):
    global count
    assert p
    count+=1

def apply(s,A):
    return tuple(y for j,b in enumerate(s) for y in (-b*A[2*j+1],b*A[2*j]))

def dist(A,B):return sum((a-b)**2 for a,b in zip(A,B))
def prefix(s,t,r):return s[:r]==t[:r]
def tail(A,r):return sum(a*a for a in A[2*r:])
def unit(n,i):return tuple(F(int(j==i)) for j in range(2*n))
for n in range(1,7):
    signs=list(product((-1,1),repeat=n))
    for s in signs:
        for t in signs:
            vals=[dist(apply(s,unit(n,2*i)),apply(t,unit(n,2*i))) for i in range(n)]
            for i,v in enumerate(vals):check(v==(0 if s[i]==t[i] else 4))
            for r in range(n+1):check(prefix(s,t,r)==all(v<=1 for v in vals[:r]))
for _ in range(1800):
    n=R.randrange(1,20);L=[tuple(F(R.randint(-12,12),R.randint(1,20)) for j in range(2*n)) for _ in range(R.randrange(6))]
    k=R.randrange(10);e=F(1,2**k)
    r=next(i for i in range(n+1) if all(4*tail(A,i)<=e for A in L))
    s=tuple(R.choice((-1,1)) for _ in range(n));t=s[:r]+tuple(R.choice((-1,1)) for _ in range(n-r))
    for A in L:
        d=dist(apply(s,A),apply(t,A));m=sum(A[j]**2 for j in range(2*n) if s[j//2]!=t[j//2])
        check(d==4*m);check(d<=4*tail(A,r)<=e)
    check(prefix(s,t,r));check(all(dist(apply(s,A),apply(t,A))<=e for A in L))
# A fixed finite set of probes cannot impose all signs in the infinite case:
# model with support in the first m blocks and arbitrary sign further out.
for m in range(12):
    n=m+1;s=(1,)*n;t=s[:-1]+(-1,)
    A=tuple(F(1,j+1) if j<2*m else F(0) for j in range(2*n))
    check(dist(apply(s,A),apply(t,A))==0)
    check(dist(apply(s,unit(n,2*m)),apply(t,unit(n,2*m)))==4)
# Boolean observations separate finite alphabets, not assumed for arbitrary constructive Type.
for n in range(1,7):
    for a in range(n):
        for b in range(n):
            check((a==b)==all((a==j)==(b==j) for j in range(n)))
# A nonempty open ball has distinct explicit endpoints; no injectivity of a constant map.
for k in range(20):
    x=F(k-9,7);y=x+F(1,2**(k+1));eps=F(1,2**k)
    check(x-eps<x<x+eps);check(x-eps<y<x+eps);check(x!=y)
print(f'PASS {count} exact rational finite-model assertions')
