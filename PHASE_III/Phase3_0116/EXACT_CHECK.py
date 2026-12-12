#!/usr/bin/env python3
"""Finite exact checks of the plane-extension proof and bilateral-shift approximants.
No test certifies an infinite-dimensional topology or the CNNA kernel."""
from fractions import Fraction as Q
from itertools import product

checks = 0
def check(x):
    global checks
    assert x
    checks += 1

def basis(n,i): return tuple(Q(i==j) for j in range(n))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def mul(k,a): return tuple(k*x for x in a)
def wedge(a,b): return tuple(x*y-y0*x0 for x,x0 in zip(a,b) for y,y0 in zip(b,a))
def matmul(a,b,n): return tuple(sum(a[i*n+k]*b[k*n+j] for k in range(n)) for i in range(n) for j in range(n))
def bracket(a,b,n): return add(matmul(a,b,n),mul(-1,matmul(b,a,n)))
def rank_extend(rows,v):
    z=list(v)
    for i,r in sorted(rows.items()):
        c=z[i]
        if c: z=[x-c*y for x,y in zip(z,r)]
    for i,x in enumerate(z):
        if x:
            rows[i]=tuple(y/x for y in z)
            return True
    return False

def lie_dim(gens,n):
    rows={}; todo=[]
    for v in gens:
        if rank_extend(rows,v): todo.append(v)
    for v in todo:
        for w in tuple(todo):
            c=bracket(v,w,n)
            if rank_extend(rows,c): todo.append(c)
    return len(rows)

for p in range(2,13):
    for k in range(1,11):
        l=Q(1,p*(p+1))*(1-Q(1,p**(2*k)))
        check(0<l<Q(1,p*(p+1)))
        check(-2<4*l-2<Q(-4,3))
        check((4*l-2).denominator>1)
check(Q(1,2*3)*(1-Q(1,4))==Q(1,8))
check(Q(2,3*3)*(1-Q(1,4))==Q(1,6))
# Seed shared line; rank-one and rank-two cross-block cases; orthogonal control.
for m in range(3,8):
    n=m+2; e=[basis(n,i) for i in range(n)]
    g=[wedge(e[i],e[j]) for i in range(m) for j in range(i+1,m)]
    for c in (Q(1,3),Q(1),Q(5)):
        a=add(e[0],mul(c,e[m])); b=add(e[1],mul(c,e[m+1]))
        check(lie_dim(g+[wedge(a,b)],n)==n*(n-1)//2)
        check(lie_dim(g+[wedge(a,e[m+1])],n)==n*(n-1)//2)
        check(lie_dim(g+[wedge(e[m],e[m+1])],n)==m*(m-1)//2+1)
    signs=[s for s in product((-1,1),repeat=m) if sum(x==-1 for x in s)%2==0]
    for i in range(m):
        check(sum(s[i] for s in signs)==0)
        for j in range(m): check(sum(s[i]*s[j] for s in signs)==(len(signs) if i==j else 0))
# Finite odd cycles have positive determinant, give the shift on every fixed finite window,
# and their inverses agree there eventually. Their operator norm distance from the shift
# is not certified by these finite checks; the compact-quotient proof gives the lower bound.
for n in range(1,41):
    cycle={i:i+1 if i<n else -n for i in range(-n,n+1)}
    inv={v:k for k,v in cycle.items()}
    check(len(cycle)==len(inv)==2*n+1)
    check((-1)**(len(cycle)-1)==1)
    for i in range(-n+1,n):
        check(cycle[i]==i+1 and inv[i]==i-1)
        check(inv[cycle[i]]==i)
# An irreducible real reflection family need not be phase retrieving in general:
# reflections in axes at 45 degrees give a signed permutation group, and diagonal
# reads do not distinguish (1,1)/sqrt2 from (1,-1)/sqrt2. The CNNA proof uses more.
u=(Q(1),Q(1));v=(Q(1),Q(-1))
for i in range(2):
    for s in product((-1,1),repeat=2):
        a=tuple(s[k]*u[(k+i)%2] for k in range(2));b=tuple(s[k]*v[(k+i)%2] for k in range(2))
        check(tuple(t*t for t in a)==tuple(t*t for t in b))
print(f'PASS {checks} exact rational checks: angle arithmetic, Lie extension, sign averaging, finite bilateral cycles and phase-read countercontrol')
