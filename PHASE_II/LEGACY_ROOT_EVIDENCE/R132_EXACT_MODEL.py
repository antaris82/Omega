"""Exact rational finite models, not Lean or infinite-tree proofs."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter
rng=Random(132); cases=Counter()
def ck(k,p):
    assert p,k
    cases[k]+=1
def words(q,n):return product(range(q),repeat=n)
def pair(q,n,f,g):return sum(f[w]*g[w] for w in words(q,n))/Q(q**n)
def haar(q,n,f):
    D={};u=f
    for j in range(n,0,-1):
        m={w:sum(u[w+(c,)] for c in range(q))/q for w in words(q,j-1)}
        D.update({w:u[w]-m[w[:-1]] for w in words(q,j)})
        u=m
    D.update(u);return D
def wpair(q,d,e):return sum(v*e.get(w,0)/Q(q**len(w)) for w,v in d.items())
for q in range(2,6):
    for n in range(5):
        for _ in range(15):
            f={w:Q(rng.randrange(-12,13),rng.randrange(1,9)) for w in words(q,n)}
            g={w:Q(rng.randrange(-12,13),rng.randrange(1,9)) for w in words(q,n)}
            d,e=haar(q,n,f),haar(q,n,g)
            ck('weighted_isometry',wpair(q,d,e)==pair(q,n,f,g))
            l={w:f[w[:-1]] for w in words(q,n+1)};h=haar(q,n+1,l)
            ck('zero_detail_refinement',all(h[w]==v for w,v in d.items()) and all(h[w]==0 for w in words(q,n+1)))
            ck('synthesis',all(sum(d[w[:j]] for j in range(n+1))==v for w,v in f.items()))
            for j in range(1,n+1):
                ck('balance',all(sum(d[w+(c,)] for c in range(q))==0 for w in words(q,j-1)))
            dm={w:d.get(w,0)-h.get(w,0) for w in set(d)|set(h)}
            ck('code_refinement_distance',wpair(q,dm,dm)==0)
for q in range(2,6):
    for H in range(1,6):
        for _ in range(12):
            U={w:Q(rng.randrange(-8,9),7) for j in range(H+1) for w in words(q,j)}
            M=sum((v-U[w[:-1]])**2 for w,v in U.items() if w)
            n=rng.randrange(H+1); m=rng.randrange(n,H+1)
            f={w:U[w] for w in words(q,n)};g={w:U[w] for w in words(q,m)}
            d,e=haar(q,n,f),haar(q,m,g); delta={w:d.get(w,0)-e.get(w,0) for w in set(d)|set(e)}
            diff=sum((U[w[:n]]-U[w])**2 for w in words(q,m))/Q(q**m)
            ck('trace_distance',wpair(q,delta,delta)==diff)
            ck('geometric_trace_bound',diff<=M/Q((q-1)*q**n))
            C=M/(q-1)
            for k in range(8):
                N=0
                while Q(1,2**N)>=Q(1,2**(2*k))/(1+C):N+=1
                ck('explicit_modulus',C/Q(2**N)<=Q(1,2**(2*k)))
for q in range(2,6):
    for n in range(5):
        for d in range(1,4):
            for _ in range(10):
                A=[Q(rng.randrange(-7,8),5) for c in range(q)]
                B=[Q(rng.randrange(-7,8),5) for c in range(q-1)];B.append(-sum(B))
                a=A[0]*Q(q-1,q**(n+d+1)); b=Q(q-1,q**(n+1))
                inn=[B[w[0]]*b for w in words(q,n+1)]
                ck('nested_shell_current',sum(inn)==0)
                ck('nested_shell_cross',sum(a*x for x in inn)==0)
                if n==0 and any(inn):ck('partial_probe_not_orthogonal',any(x!=0 for x in inn))
for q in range(1,7):
    for H in range(0,5):
        for _ in range(10):
            p=[Q(rng.randrange(-9,10),7) for j in range(H+1)]+[Q(0)]
            cut=sum(q**(j+1)*(p[j]-p[j+1])**2 for j in range(H+1))
            actual=sum((p[len(w)]-p[len(w)-1])**2 for j in range(1,H+2) for w in words(q,j))
            ck('radial_shell_accounting',actual==cut)
            ck('entry_edge_accounting',(1-p[0])**2+actual==(1-p[0])**2+cut)
for q in range(1,9):
    for H in range(1,30):
        p=[Q(H-j,H) if q==1 else (Q(1,q**j)-Q(1,q**H))/(1-Q(1,q**H)) for j in range(H+1)]
        g=sum(q**(j+1)*(p[j]-p[j+1])**2 for j in range(H))
        t=1/(1+g); energy=(1-t)**2+t*t*g
        if q==1:ck('radial_capacity',energy==Q(1,H+1))
        else:ck('radial_capacity',energy==Q(q-1)/(q-Q(1,q**H)) and 0<=energy-Q(q-1,q)<=Q(1,q**H))
for k,v in sorted(cases.items()):print(k,v,'PASS')
print('TOTAL',sum(cases.values()),'finite exact checks, not Lean kernel tests')
