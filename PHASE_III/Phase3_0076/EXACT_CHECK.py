from fractions import Fraction as Q
from itertools import combinations
from collections import defaultdict
import random

count = 0
def check(a,b):
    global count
    assert a == b, (a,b)
    count += 1

def add(*vectors):
    out = defaultdict(Q)
    for vector in vectors:
        for k,v in vector.items(): out[k] += v
    return {k:v for k,v in out.items() if v}
def scale(c,v): return {k:c*x for k,x in v.items() if c*x}
def sub(u,v): return add(u,scale(-1,v))
def unit(e): return {e:Q(1)}
def energy(v): return sum(x*x for x in v.values())
def normal(parent,children): return add(scale(-1,unit(parent)),*(unit(c) for c in children))
def local(parent,c,cs):
    return add(normal(parent,cs),*(sub(normal(parent,[c]+[x for x in cs if x!=d]),normal(parent,[d]+[x for x in cs if x!=d])) for d in cs))

# All omitted-list witnesses are within a fixed q+1 pool. Nonzero vector,
# count and subset validated independently from the telescoping formula.
for q in range(1,9):
    pool=list(range(q+1))
    for c in pool:
        cs=[x for x in pool if x!=c]
        for d in cs:
            tail=[x for x in cs if x!=d]
            check(len(tail)+1,q)
            check(set([d]+tail),set(cs))
            check(len(set([c]+tail)),q)
            check(sub(normal(-1,[c]+tail),normal(-1,[d]+tail)),sub(unit(c),unit(d)))
        u=local(-1,c,cs)
        check(u,sub(scale(q,unit(c)),unit(-1)))
        check(energy(u),q*q+1)
        check(u==sub(scale(q+2,unit(c)),unit(-1)),False)
        check(sub(normal(-1,[c]+cs),normal(-1,cs)),unit(c))
# Distinct arities reconstruct each edge exactly.
for q,s in combinations(range(1,13),2):
    c=0; a=local(-1,c,list(range(1,q+1))); b=local(-1,c,list(range(1,s+1)))
    check(sub(a,b),scale(q-s,unit(c)))
    check(scale(Q(1,q-s),sub(a,b)),unit(c))
# Construct the actual weighted sums of marked normals, not just endpoint formula.
for q in range(1,9):
    u={}; avg={}
    for n in range(1,31):
        k=n-1; parent=('chain',n); c=('chain',k)
        cs=[('side',k,i) for i in range(q)]
        d=local(parent,c,cs)
        u=add(u,scale(Q(1,q**n),d))
        check(u,sub(unit(('chain',0)),scale(Q(1,q**n),unit(('chain',n)))))
        check(energy(sub(unit(('chain',0)),u)),Q(1,q**(2*n)))
        avg=add(avg,u)
        err=energy(sub(unit(('chain',0)),scale(Q(1,n),avg)))
        check(err,sum(Q(1,n*n*q**(2*j)) for j in range(1,n+1)))
        check(err<=Q(1,n),True)
        if q==1: check(err,Q(1,n))
# Constructive finite-support reconstruction through a common ancestor.
rng=random.Random(7601)
for q in range(1,7):
    for _ in range(35):
        # Distinct chain edges suffice to test the transport coefficients;
        # side labels in each step are separate and cancel exactly.
        coeff=[Q(rng.randrange(-7,8),rng.randrange(1,9)) for _ in range(8)]
        common=7; X=add(*(scale(a,unit(('chain',i))) for i,a in enumerate(coeff)))
        Y={}; residual=Q(0)
        for i,a in enumerate(coeff):
            d=common-i; residual+=a*Q(1,q**d)
            for k in range(i,common):
                Y=add(Y,scale(a*Q(1,q**(k-i+1)),local(('chain',k+1),('chain',k),[('side',k,j) for j in range(q)])))
        check(X,add(Y,scale(residual,unit(('chain',common)))))
        check(energy(sub(X,Y)),residual*residual)
# Radial Cauchy profile: explicit finite coordinate arrays by multiplicity;
# only finite rational checks, not a proof of named diagonal completeness.
for q in range(2,9):
    r=Q(1,q)
    for h in range(8):
        for k in range(8):
            L=max(h,k)+1
            def profile(H,n):return r**(n+1) if n<=H else Q(0)
            def drop(H,n):return (Q(0) if n==0 else profile(H,n-1))-profile(H,n)
            e=sum(q**n*(drop(h,n)-drop(k,n))**2 for n in range(L+1))
            check(e,0 if h==k else r**(h+2)+r**(k+2))
            check(e<=Q(1,2**min(h,k)),True)
print(f'PASS {count} exact rational assertions; finite model checks, not kernel proofs')
