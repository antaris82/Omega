#!/usr/bin/env python3
"""Independent finite rational model checks, not Lean proofs or axiom tests."""
from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter
R = Random(128)
counts=Counter()
def ck(name, condition):
    assert condition, name
    counts[name]+=1
def val(): return Q(R.randrange(-12,13),R.randrange(1,9))
def words(q,n): return list(product(range(q),repeat=n))
def pair(f,g): return sum((x*y for x,y in zip(f,g)),Q(0))/len(f)
# Exterior masks and two-sided transfer inequality (finite primitive gradient model).
for _ in range(2500):
    n=R.randrange(1,18); a=[val() for _ in range(n)]; b=[val() for _ in range(n)]
    A={i for i in range(n) if R.randrange(2)}; B={i for i in range(n) if R.randrange(2)}; C=A|B
    def E(f,S): return sum((x*x for i,x in enumerate(f) if i not in S),Q(0))
    s=[x+y for x,y in zip(a,b)]
    ck('exterior_cover', E(a,C)<=E(a,A))
    ck('exterior_triangle', E(s,C)<=2*E(a,A)+2*E(b,B))
    ck('exterior_recovery', E(b,C)<=2*E(a,A)+2*E(s,B))
# Uniform value bound and normalized quadratic mean.
for _ in range(2500):
    n=R.randrange(1,28); delta=Q(R.randrange(1,9),R.randrange(2,15)); f=[delta*Q(R.randrange(-8,9),8) for _ in range(n)]
    ck('real_mean_rational_proxy', pair(f,f)<=delta*delta)
# Nonredundant levels: finite detail blocks, recursive analysis/synthesis, bilinear split.
for q in range(1,6):
    for n in range(1,5):
        for _ in range(35):
            a=[val() for _ in range(q**n)]; b=[val() for _ in range(q**n)]
            aa=a[:]; bb=b[:]; pa=Q(0); details=[]
            for depth in range(n,0,-1):
                size=q**(depth-1)
                # most recent label is the head of the stored word; children are separated by size.
                ma=[sum((aa[c*size+i] for c in range(q)),Q(0))/q for i in range(size)]
                mb=[sum((bb[c*size+i] for c in range(q)),Q(0))/q for i in range(size)]
                da=[aa[c*size+i]-ma[i] for c in range(q) for i in range(size)]
                db=[bb[c*size+i]-mb[i] for c in range(q) for i in range(size)]
                ck('haar_balance',all(sum(da[c*size+i] for c in range(q))==0 for i in range(size)))
                ck('haar_orthogonal',pair(ma*q,db)==0)
                ck('haar_bilinear_split',pair(aa,bb)==pair(ma,mb)+pair(da,db))
                ck('haar_contraction',pair(ma,ma)<=pair(aa,aa))
                details.append(da);pa+=pair(da,db);aa=ma;bb=mb
            ck('haar_recursive_form',pair(a,b)==pair(aa,bb)+pa)
            for d in reversed(details): aa=[x+y for x,y in zip(aa*q,d)]
            ck('haar_recursive_synthesis',aa==a)
# Suffix-cylinder restriction bound and local-energy estimate in finite selected trees.
for q in range(2,5):
    for n in range(1,5):
        W=words(q,n)
        for _ in range(70):
            k=R.randrange(n+1); d=n-k; u=tuple(R.randrange(q) for _ in range(d))
            f={w:val() for w in W}; local=[f[w+u] for w in words(q,k)]
            whole=pair(list(f.values()),list(f.values()))
            ck('suffix_normalization',pair(local,local)<=q**d*whole)
            V={w:val() for m in range(n) for w in words(q,m)}; V.update({w:Q(0) for w in W})
            window=sum(((V[w]-V[(c,)+w])**2 for m in range(n) for w in words(q,m) for c in range(q)),Q(0))
            ck('local_null_capacity',V[()]**2<=Q(2,q-1)*window)
# Mask ratio, positive gap and elementary linear energy-independent decay estimate.
for q in range(2,25):
    for a in range(1,q):
        r=Q(a,q); d=1-r
        for n in range(0,23):
            p=r**n
            ck('mask_mass',Q(a**n,q**n)==p)
            ck('mask_gap',p*(1+n*d)<=1)
            ck('mask_monotone',r*p<=p)
        for k in range(1,9):
            e=Q(1,2**k); N=(1/(e*d)).__ceil__()
            # large N evaluated via the exact derived linear bound rather than huge powers
            ck('mask_archimedean_budget',Q(1,1+N*d)<e)
# Independent exact DtN model of a two-branch unit tree with a as middle terminal.
for g in [Q(1),Q(1,2),Q(3,7),Q(4,3)]:
    for h in [Q(1),Q(1,3),Q(5,4)]:
        ab=((g,-g,Q(0)),(-g,g,Q(0)),(Q(0),Q(0),Q(0)))
        ac=((h,Q(0),-h),(Q(0),Q(0),Q(0)),(-h,Q(0),h))
        end1=tuple(tuple(ab[i][j]+ac[i][j] for j in range(3)) for i in range(3))
        end2=tuple(tuple(ac[i][j]+ab[i][j] for j in range(3)) for i in range(3))
        ck('response_predecessors',ab!=ac and end1==end2)
for k,v in sorted(counts.items()): print(f'{k}: {v} PASS')
print('TOTAL',sum(counts.values()),'finite exact checks; not a kernel test')
