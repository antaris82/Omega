"""Exact finite checks of the ordinary-model overlap argument. No Lean evaluation."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from collections import Counter
from R183_FINITE_SECTOR_MODEL import basis,projector
C=Counter()
def check(t,k):
    assert t,k
    C[k]+=1

def h(j,i):return 1 if i<j else -j if i==j else 0
@lru_cache(None)
def flow(v,a,j,N):
    return {v+w:F(h(j,w[0]),a**(r-1)) for r in range(1,N-len(v)+1)
            for w in product(range(a),repeat=r) if h(j,w[0])}
def dot(x,y):
    if len(x)>len(y):x,y=y,x
    return sum((c*y.get(e,0) for e,c in x.items()),F(0))
def geom(a,d):return sum((F(1,a**r) for r in range(d)),F(0))
def overlap(v,a,j,w,b,k,N):
    if len(v)>len(w):return overlap(w,b,k,v,a,j,N)
    if w[:len(v)]!=v:return F(0)
    s=w[len(v):];D=N-len(w)
    if not s:return sum(h(j,c)*h(k,c) for c in range(min(a,b)))*geom(max(a,b),D)
    if any(c>=a for c in s):return F(0)
    return F(h(j,s[0]),a**len(s))*sum(h(k,c) for c in range(min(a,b)))*geom(max(a,b),D)

def test(v,a,j,w,b,k,N):
    x=dot(flow(v,a,j,N),flow(w,b,k,N))
    check(x==overlap(v,a,j,w,b,k,N),'explicit_flow_overlap')
    return x
for N in (2,3,4):
    for a,b in product(range(2,6),repeat=2):
        for j,k in product(range(1,a),range(1,b)):
            test((),a,j,(),b,k,N)
            for c in range(6):test((),a,j,(c,),b,k,N)
            if N>=3:
                for c,d in product(range(3),repeat=2):test((),a,j,(c,d),b,k,N)
            test((0,),a,j,(1,),b,k,N)
    flow.cache_clear()
for a,b in product(range(2,7),repeat=2):
    r=max(a,b)+1
    for j,k in product(range(1,a),range(1,b)):
        check(test((),a,j,(0,),r,r-1,3)!=0,'same_root_bridge')
        check(test((),b,k,(0,),r,r-1,3)!=0,'same_root_bridge')
for c in range(10):
    j=max(1,c);a=j+1;b=a+1
    check(test((),a,j,(c,),b,a,2)!=0,'parent_child_bridge')
for q,N in [(2,1),(2,2),(3,2),(4,2),(5,2),(6,1)]:
    E=[w for n in range(1,N+1) for w in product(range(q),repeat=n)]
    P=projector(basis(E,(),q,N))
    for i,j in product(range(q),repeat=2):
        ii=E.index((i,));jj=E.index((j,))
        coeff=sum(F(flow((),q,k,N).get((i,),0)*flow((),q,k,N).get((j,),0),dot(flow((),q,k,N),flow((),q,k,N))) for k in range(1,q))
        check(P[ii][jj]==coeff,'primitive_root_block')
    for c in range(q):check(1-F(q-1,q)**2==F(2*q-1,q*q),'infinite_edge_approx_error')
    if N>1:
        for A in (projector(basis(E,(c,),q,N)) for c in range(q)):
            for i in range(q):
                ii=E.index((i,))
                check(not any(A[ii]) and not any(row[ii] for row in A),'child_omits_parent_edges')
        check(P[E.index((0,))][E.index((1,))]!=0,'parent_not_generated_by_children')
for a in range(-6,7):
    s=F(a,3);check(s*s+1>=1,'square_obstruction')
print('R185 GLOBAL MODEL PASS',sum(C.values()),dict(C))
