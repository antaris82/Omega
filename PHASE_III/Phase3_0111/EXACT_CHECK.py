#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from collections import Counter

assert __debug__
counts=Counter()
def check(name,h):
    assert h,name
    counts[name]+=1

def mm(A,B):
    return tuple(tuple(sum(a*b for a,b in zip(row,col)) for col in zip(*B)) for row in A)
def tr(A): return tuple(zip(*A))
def sm(c,A): return tuple(tuple(c*x for x in row) for row in A)
def sub(A,B): return tuple(tuple(a-b for a,b in zip(x,y)) for x,y in zip(A,B))
I=((Q(1),Q(0)),(Q(0),Q(1)))
for p in range(2,9):
    for s in range(1,8):
        c=Q(1,p**s); a=c*c; G=((Q(1),c),(c,Q(1)))
        P=((Q(1),c),(Q(0),Q(0))); T=((Q(0),Q(0)),(c,Q(1)))
        U=mm(sub(sm(2,P),I),sub(sm(2,T),I))
        C=sub(mm(P,T),mm(T,P))
        check('commutator squared norm',mm(mm(tr(C),G),C)==sm(a*(1-a),G))
        check('energy conservation',mm(mm(tr(U),G),U)==G)
        X=((Q(1),),(Q(0),))
        for n in range(1,21):
            X=mm(U,X); R=mm(sub(I,P),X)
            L=mm(mm(tr(R),G),R)[0][0]
            check('leakage lower and upper',0<=L<=min(Q(1),4*n*n*a*(1-a)))
            if n==1: check('single step leakage',L==4*a*(1-a))

for p in range(2,7):
    for j in range(1,5):
        w=[Q(1,p**k) for k in range(j+1)]; x=[Q(k-2,3) for k in range(j+1)]
        W=sum(w); m=sum(a*b for a,b in zip(w,x))/W
        def energy(z):return sum(a*(b-z)**2 for a,b in zip(w,x))
        s=[Q(1,p),Q(1,p*p),Q(0),Q(0)]
        edges=[(0,2,Q(1,p)),(2,3,Q(1,p*p)),(1,3,Q(1,p**3))]
        for v in product((m,m+1,m-1),repeat=4):
            e=sum(a*energy(z) for a,z in zip(s,v))+sum(k*(v[i]-v[j])**2 for i,j,k in edges)
            defect=sum(a*W*(z-m)**2 for a,z in zip(s,v))+sum(k*(v[i]-v[j])**2 for i,j,k in edges)
            check('exterior square split',e==sum(s)*energy(m)+defect)
            check('connected exterior uniqueness',(defect==0)==all(z==m for z in v))
        check('disconnected zero component',sum(s)*energy(m)==sum(a*energy(z) for a,z in zip(s,[m,m,m+1,m-1])))

# A rigorous infinite tail bound for Claude's operator-norm construction.
# K_p < 1/p, (1-p^-4)^-1 <= 16/15, 2x^r+x^(2r) <= 3x^r.
# For any r>=0 the discarded tail p>N is <= (16/5)N^(-2r-2)/(2r+2).
def weight(p): return Q((p-1)**2,(p**3-1)*p*p)
def summand(p,r):
    x=Q(1,p*p)
    return weight(p)*(2*x**r+x**(2*r))/(1-x*x)
def bound(M,r,N=100):
    return sum(summand(p,r) for p in range(M+1,N+1))+Q(16,5*(2*r+2)*N**(2*r+2))
for p in range(2,101):
    check('weight envelope',weight(p)<Q(1,p**3))
for R in (2,5,10,15,20):
    val,M,r=min((bound(M,R-M+1),M,R-M+1) for M in range(2,R+2))
    # A decimal power-of-ten upper bound, rounded strictly upward, using exact fractions.
    e=0
    while val < Q(1,10**(e+1)): e+=1
    den=10**(e+2); num=(val.numerator*den+val.denominator-1)//val.denominator
    check('rigorous rounded envelope',val<=Q(num,den))
    print(f'RANK {R}: M={M}, r={r}, rigorous bound <= {num}/10^{e+2}')
print('PASS',sum(counts.values()),dict(sorted(counts.items())))
