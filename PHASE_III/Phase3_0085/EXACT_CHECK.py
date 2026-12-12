#!/usr/bin/env python3
"""Independent exact finite models; not Lean execution or an infinite-carrier proof."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random
counts=Counter(); rng=Random(85)
def check(tag, b):
    assert b, tag
    counts[tag]+=1
def ball(q,n):
    return [w for k in range(n+1) for w in product(range(q),repeat=k)]
def edges(q,n):
    return [()] + [w for w in ball(q,n+1) if w]
def normal(q,w):
    return {w:Q(-1), **{(c,)+w:Q(1) for c in range(q)}}
def pair(x,y):
    return sum((v*y.get(e,0) for e,v in x.items()), Q(0))
def add(x,y,t=1):
    return {e:x.get(e,0)+t*y.get(e,0) for e in x.keys()|y.keys()}
def grad(q,vs,a):
    es={}
    for w in vs:
        es=add(es,normal(q,w),a[w])
    return es
def solve(G,j):
    M=[list(map(Q,row))+[Q(x)] for row,x in zip(G,j)]
    n=len(M)
    for k in range(n):
        assert M[k][k]>0
        for i in range(k+1,n):
            if M[i][k]:
                f=M[i][k]/M[k][k]
                for z in range(k,n+1):M[i][z]-=f*M[k][z]
    a=[Q(0)]*n
    for i in range(n-1,-1,-1):a[i]=(M[i][-1]-sum(M[i][k]*a[k] for k in range(i+1,n)))/M[i][i]
    return a
for q in range(1,5):
    for n in range(3):
        vs=ball(q,n); ns=[normal(q,w) for w in vs]; es=edges(q,n)
        H=[[Q(0) for _ in vs] for _ in vs]
        for i,w in enumerate(vs):
            for k,v in enumerate(vs):
                if i!=k and ((w and w[1:]==v) or (v and v[1:]==w)):
                    H[i][k]=-1; H[i][i]+=1
            if len(w)==n:H[i][i]+=q
        G=[[pair(x,y) for y in ns] for x in ns]
        for i,w in enumerate(vs):
            for k,v in enumerate(vs):
                check('gram_action',G[i][k]==H[i][k]+int(i==k==0))
        for _ in range(12):
            a={w:Q(rng.randrange(-7,8),rng.randrange(1,8)) for w in vs}
            X=grad(q,vs,a)
            for i,w in enumerate(vs):
                par=a.get(w[1:],0) if w else 0
                row=a[w]-par+sum(a[w]-a.get((c,)+w,0) for c in range(q))
                check('current_row',pair(X,ns[i])==row==sum(G[i][k]*a[v] for k,v in enumerate(vs)))
                check('incoming_and_outgoing',X[w]==(par-a[w]))
            data={e:Q(rng.randrange(-8,9),rng.randrange(1,9)) for e in es}
            data[(q,)]=Q(3,5) # outside the selected sector
            j=[pair(data,Nw) for Nw in ns]
            for w,jw in zip(vs,j):check('rational_source',jw==-data[w]+sum(data[(c,)+w] for c in range(q)))
            u=solve(H,j); g=solve(H,[Q(1)]+[Q(0)]*(len(vs)-1)); assert g[0]>0
            corr=[v-u[0]/(1+g[0])*gw for v,gw in zip(u,g)]
            check('corrected_solve',corr==solve(G,j))
            P=grad(q,vs,dict(zip(vs,corr))); R=add(data,P,-1)
            for Nw in ns:check('residual_normal',pair(R,Nw)==0)
            Y=grad(q,vs,a); D=add(P,Y,-1); RY=add(data,Y,-1)
            check('residual_span',pair(R,D)==0)
            check('best_pythagoras',pair(RY,RY)==pair(R,R)+pair(D,D))
            check('off_sector_preserved',R[(q,)]==data[(q,)])
            # Nested finite spaces: zero-extended smaller coefficients stay in the larger span.
            if n:
                small=ball(q,n-1); coeff=solve([[pair(normal(q,w),normal(q,v)) for v in small] for w in small], [pair(data,normal(q,w)) for w in small])
                P0=grad(q,small,dict(zip(small,coeff))); diff=add(P,P0,-1)
                check('nested_energy',pair(P,P)==pair(P0,P0)+pair(diff,diff))
            # A rational arbitrary right side need not be the normal source of this X.
            jbad=j[:];jbad[0]+=1
            check('source_mismatch',pair(R,ns[0])!=jbad[0]-j[0])
# At N=0, both shunts are necessary.
for q in range(1,6):
    check('depth_zero',pair(normal(q,()),normal(q,()))==q+1)
    check('root_missing',Q(1,q)*Q(q+1)!=1)
print('PASS',sum(counts.values()))
for k,v in sorted(counts.items()):print(k,v)
