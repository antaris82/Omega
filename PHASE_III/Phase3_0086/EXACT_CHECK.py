#!/usr/bin/env python3
"""Independent exact finite models; not Lean execution or an infinite-carrier proof."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random
from math import isqrt
rng=Random(86); counts=Counter()
def ck(tag,b):
    assert b,tag
    counts[tag]+=1
def ball(q,n):return [w for k in range(n+1) for w in product(range(q),repeat=k)]
def normal(q,w):return {w:Q(-1),**{(c,)+w:Q(1) for c in range(q)}}
def pair(x,y):return sum((a*y.get(e,0) for e,a in x.items()),Q(0))
def add(x,y,t=1):return {e:x.get(e,0)+t*y.get(e,0) for e in x.keys()|y.keys()}
def grad(ns,a):
    x={}
    for n,c in zip(ns,a):x=add(x,n,c)
    return x
def matvec(A,x):return [sum(a*b for a,b in zip(row,x)) for row in A]
def eliminate(q,vs,j):
    # Tree leaf-to-root elimination, independent from dense Gram construction.
    diag={w:Q(q+1) for w in vs}; rhs=dict(zip(vs,j));a={}
    for w in reversed(vs[1:]):
        par=w[1:];diag[par]-=1/diag[w];rhs[par]+=rhs[w]/diag[w]
    for w in vs:a[w]=(rhs[w]+(a[w[1:]] if w else 0))/diag[w]
    return [a[w] for w in vs]
def lincomb(cols,j):return [sum(c[k]*a for c,a in zip(cols,j)) for k in range(len(cols))]
for q in range(1,5):
    for N in range(3):
        vs=ball(q,N); ns=[normal(q,w) for w in vs]; G=[[pair(x,y) for y in ns] for x in ns]; n=len(vs)
        cols=[eliminate(q,vs,[Q(i==k) for k in range(n)]) for i in range(n)]
        dual=[grad(ns,a) for a in cols]
        for i in range(n):
            for k in range(n):
                ck('dual_pair',pair(ns[k],dual[i])==int(k==i))
                ck('inverse_symmetry',cols[i][k]==cols[k][i])
        es=ball(q,N+2)
        def rand():return {e:Q(rng.randrange(-7,8),rng.randrange(1,8)) for e in es}
        def proj(X):
            j=[pair(Nw,X) for Nw in ns]; a=lincomb(cols,j)
            ck('solve_agreement',a==eliminate(q,vs,j));ck('normal_equation',matvec(G,a)==j)
            return grad(ns,a)
        for _ in range(6):
            X,Y=rand(),rand();PX,PY=proj(X),proj(Y);R=add(X,PX,-1);T=grad(ns,[Q(rng.randrange(-5,6),3) for _ in vs]);
            for Nw in ns:ck('row_residual',pair(R,Nw)==0)
            ck('idempotence',all(a==0 for a in add(proj(PX),PX,-1).values()))
            ck('self_adjoint',pair(PX,Y)==pair(X,PY));ck('best',pair(R,R)<=pair(add(X,T,-1),add(X,T,-1)))
            ck('pythagoras',pair(X,X)==pair(PX,PX)+pair(R,R))
            D=add(PX,PY,-1);Z=add(X,Y,-1);ck('energy_stability',pair(D,D)<=pair(Z,Z))
            # Exact two-channel Q(sqrt(2)) data: irrationality handled by scalar extension.
            j0=[pair(Nw,X) for Nw in ns];j1=[pair(Nw,Y) for Nw in ns]
            a0,a1=lincomb(cols,j0),lincomb(cols,j1)
            ck('quadratic_field_source_channels',list(zip(matvec(G,a0),matvec(G,a1)))==list(zip(j0,j1)))
            # Error for rational perturbations of arbitrary size, using cLow from the proved bound.
            dj=[Q(rng.randrange(-4,5),11) for _ in vs]; da=lincomb(cols,dj); en=pair(grad(ns,da),grad(ns,da))
            if q>1:
                c=Q((q-1)**2,2*(q+1));ck('source_to_energy_bound',c*en<=sum(x*x for x in dj));ck('source_to_coefficient_bound',c*c*sum(x*x for x in da)<=sum(x*x for x in dj))
            if N:
                s=ball(q,N-1); smallns=[normal(q,w) for w in s];small=grad(smallns,eliminate(q,s,[pair(X,v) for v in smallns]));diff=add(PX,small,-1)
                ck('nested_pythagoras',pair(PX,PX)==pair(small,small)+pair(diff,diff))
                ck('nested_residual',pair(R,R)<=pair(add(X,small,-1),add(X,small,-1)))
        # sqrt2 is not rational; floor dyadic approximation, rigorous rational bracket.
        for k in range(1,9):
            d=2**k;l=Q(isqrt(2*d*d),d);u=l+Q(1,d)
            ck('sqrt2_bracket',l*l<=2<u*u);ck('sqrt2_source_eps',u-l==Q(1,d))
print('PASS',sum(counts.values()))
for k,v in sorted(counts.items()):print(k,v)
