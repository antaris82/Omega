#!/usr/bin/env python3
"""Independent exact finite-coordinate model with analytically summed uniform tails; not Lean execution."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
from random import Random
rng=Random(88); counts=Counter()
def ck(tag,p):
    assert p,tag
    counts[tag]+=1
def level(q,n): return list(product(range(q),repeat=n))
def ball(q,n): return [w for k in range(n+1) for w in level(q,k)]
def solve(A,b):
    A=[list(map(F,row))+[F(x)] for row,x in zip(A,b)];n=len(b)
    for i in range(n):
        a=A[i][i];assert a
        A[i]=[x/a for x in A[i]]
        for j in range(n):
            if j!=i:
                a=A[j][i];A[j]=[x-a*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]
for q in range(2,5):
    c=F(1,q-1); k=F(q-1,q)
    ck('tail_factor',1/k-1==c<=1)
    for H in range(1,3):
        W=ball(q,H);L=level(q,H);d=len(W)+len(L);zero=[F(0)]*d
        wt=[F(1)]*len(W)+[c]*len(L)
        def pair(x,y):return sum((a*b*w for a,b,w in zip(x,y,wt)),F(0))
        def E(x):return pair(x,x)
        def add(x,y,t=1):return [a+t*b for a,b in zip(x,y)]
        def scale(t,x):return [t*a for a in x]
        def comb(B,a):
            x=zero[:]
            for b,t in zip(B,a):x=add(x,b,t)
            return x
        def proj(B,x):return comb(B,solve([[pair(a,b) for b in B] for a in B],[pair(a,x) for a in B]))
        flows=[[F(int(v[:len(w)]==w)) for w in W]+[F(int(u==v)) for u in L] for v in L]
        radial=scale(-k,comb(flows,[F(1,q**H)]*len(L)))
        ck('radial_energy',E(radial)==k)
        normals={w:[F(-int(u==w)+int(len(u)==len(w)+1 and u[:-1]==w)) for u in W]+[F(0)]*len(L) for w in ball(q,H-1)}
        for _ in range(8):
            x=[F(rng.randrange(-5,6),rng.randrange(1,6)) for w in W]+[F(0)]*len(L)
            f=proj(flows,x);b=scale(pair(x,radial)/k,radial);p=add(f,b,-1);v=add(x,f,-1)
            ck('decomposition',add(add(v,b),p)==x)
            ck('orthogonality',pair(v,b)==pair(v,p)==pair(b,p)==0)
            ck('energy_split',E(x)==E(v)+E(b)+E(p))
            ck('zero_incoming_flow',p[0]==0)
            for n in normals.values():ck('annihilator',pair(p,n)==pair(b,n)==0)
            for N in range(H):
                B=[normals[w] for w in ball(q,N)];y=[a if i<len(W) and len(W[i])<=N+1 else F(0) for i,a in enumerate(v)]
                z=add(v,y,-1);a=proj(B,v);u=add(y,proj(B,y),-1)
                front=[W.index(w) for w in level(q,N+1)]
                ck('front_energy',sum(u[i]**2 for i in front)<=E(u))
                ck('same_cut_projection',proj(B,y)==a)
                ck('residual_bound',E(u)<=c*E(z))
                ck('galerkin_bound',E(add(v,a,-1))<=(1+c)*E(z)<=2*E(z))
                ck('projected_component',proj(B,x)==a)
                ck('radial_obstruction',proj(B,radial)==zero)
                for j in range(1,5):
                    eps=F(1,2**j);delta=[F(rng.choice([-1,1]),2**j*d) for _ in range(d)];yr=add(v,delta)
                    qa=proj(B,yr)
                    ck('rational_input_error',E(delta)<=eps)
                    ck('stability',E(add(qa,a,-1))<=E(delta))
                    ck('witness_triangle',E(add(v,qa,-1))<=2*(E(add(v,a,-1))+eps))
                    ck('dyadic_shift',4*F(1,2**(j+2))==eps)
for tag,n in sorted(counts.items()):print(tag,n)
print('TOTAL',sum(counts.values()),'PASS')
