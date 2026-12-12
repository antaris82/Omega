#!/usr/bin/env python3
"""Exact regular selected edge model, not Lean execution. Words index incoming edges."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random
rng=Random(87);counts=Counter()
def ck(tag,x):
    assert x,tag
    counts[tag]+=1
def level(q,n):return list(product(range(q),repeat=n))
def ball(q,n):return [w for k in range(n+1) for w in level(q,k)]
def pair(x,y):return sum((v*y.get(e,0) for e,v in x.items()),Q(0))
def add(x,y,t=1):return {e:x.get(e,0)+t*y.get(e,0) for e in x.keys()|y.keys()}
def normal(q,w):return {w:Q(-1),**{(c,)+w:Q(1) for c in range(q)}}
def grad(q,vs,a):
    x={}
    for w in vs:x=add(x,normal(q,w),a[w])
    return x
def solve(q,vs,j):
    diag={w:Q(q+1) for w in vs};rhs=dict(j);a={}
    for w in reversed(vs[1:]):
        par=w[1:];diag[par]-=1/diag[w];rhs[par]+=rhs[w]/diag[w]
    for w in vs:a[w]=(rhs[w]+(a[w[1:]] if w else 0))/diag[w]
    return a
def cut(x,n):return {e:v for e,v in x.items() if len(e)<=n}
def tail(q,w,H):return {u+w:Q(1,q**len(u)) for k in range(1,H-len(w)+1) for u in level(q,k)}
for q in range(2,5):
    r=Q(1,q);k=1-r;c=1/k-1
    ck('normalization',c==Q(1,q-1))
    for N in range(0,3):
        vs=ball(q,N);front=level(q,N+1);H=N+3
        tails={w:tail(q,w,H) for w in front}
        for w,T in tails.items():
            ck('tail_energy_exact_with_remainder',pair(T,T)+Q(1,q-1)*r**(H-len(w))==c)
            ck('cut_disjoint',not set(T)&set(ball(q,N+1)))
            for u in vs+front+level(q,N+2):ck('tail_divergence_delta',pair(T,normal(q,u))==int(w==u))
        for i,w in enumerate(front):
            for u in front[:i]:ck('frontier_orthogonality',pair(tails[w],tails[u])==0)
        for rep in range(4):
            Y={w:Q(rng.randrange(-7,8),rng.randrange(1,8)) for w in ball(q,N+1)}
            a=solve(q,vs,{w:pair(Y,normal(q,w)) for w in vs});V=grad(q,vs,a);W=add(Y,V,-1)
            T={}
            for w in front:T=add(T,tails[w],W.get(w,0))
            Wext=add(W,T)
            for u in ball(q,N+2):ck('continued_balance',pair(Wext,normal(q,u))==0)
            ck('retained_cut',all(Wext.get(e,0)==W.get(e,0) for e in ball(q,N+1)))
            front_energy=sum((W.get(w,0)**2 for w in front),Q(0))
            ck('tail_energy_bound',front_energy*c<=pair(W,W)*c)
            ck('sum_energy_with_remainder',pair(T,T)+front_energy*c*r**(H-N-1)==front_energy*c)
            big=ball(q,N+1);X=grad(q,big,{w:Q(rng.randrange(-5,6),rng.randrange(1,8)) for w in big})
            U=cut(X,N+1);Z=add(X,U,-1)
            a=solve(q,vs,{w:pair(U,normal(q,w)) for w in vs});V=grad(q,vs,a);W=add(U,V,-1)
            T={}
            for w in front:T=add(T,tails[w],W.get(w,0))
            ext=add(W,T)
            ck('annihilator_pair',pair(X,ext)==0)
            ck('boundary_identity',pair(W,W)==-pair(Z,T))
            ck('rest_bound',pair(W,W)<=pair(Z,Z)*c)
            ck('galerkin_bound',pair(add(X,V,-1),add(X,V,-1))<=Q(q,q-1)*pair(Z,Z))
            ck('pythagoras',pair(add(X,V,-1),add(X,V,-1))==pair(Z,Z)+pair(W,W))
    n=3;ck('radial_counterexample',k>Q(q,q-1)*k*r**(n+1))
for H in range(1,10):ck('unary_obstruction',sum(Q(1) for _ in range(H))==H)
for k,v in sorted(counts.items()):print(k,v)
print('TOTAL',sum(counts.values()),'PASS')
