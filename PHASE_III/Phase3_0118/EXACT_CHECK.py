#!/usr/bin/env python3
"""Finite rational comparison checks only; no kernel or universal claim."""
from fractions import Fraction as F
from random import Random

rng = Random(30118)
count = 0

def check(p):
    global count
    assert p
    count += 1

def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]

def mul(A,B):
    return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*B)] for row in A]

def tr(A):
    return list(map(list,zip(*A)))

def rank(A):
    A=[row[:] for row in A]
    r=0
    for j in range(len(A[0])):
        k=next((k for k in range(r,len(A)) if A[k][j]),None)
        if k is None: continue
        A[r],A[k]=A[k],A[r]
        v=A[r][j]; A[r]=[x/v for x in A[r]]
        for k in range(r+1,len(A)):
            v=A[k][j]; A[k]=[x-v*y for x,y in zip(A[k],A[r])]
        r+=1
        if r==len(A): break
    return r

for n in range(3,8):
    for r in range(1,n):
        for rep in range(6):
            W=eye(n); c=0; L=0; exposure=[F(0)]*n
            for j in range(8):
                v=[F(rng.randint(-2,2)) for _ in range(n)]
                typ=rng.randrange(3)
                if typ==0: v[r:]=[F(0)]*(n-r)
                if typ==1: v[:r]=[F(0)]*r
                if not any(v): v[rng.randrange(n)]=F(1)
                d=sum(x*x for x in v)
                R=[[F(i==k)-2*v[i]*v[k]/d for k in range(n)] for i in range(n)]
                c+=int(any(v[:r]) and any(v[r:]))
                L+=1
                for k in range(n):
                    p=v[k]*v[k]/d
                    exposure[k]+=4*min(p,1-p)
                W=mul(R,W)
                check(mul(tr(W),W)==eye(n))
                B=[row[r:] for row in W[:r]]; C=[row[:r] for row in W[r:]]
                check(rank(B)<=c); check(rank(C)<=c)
                check(sum(x*x for row in B for x in row)<=c)
                for k in range(r,n):
                    t=sum(W[i][k]**2 for i in range(r))
                    check(t<=L*exposure[k])
                    for a in range(r):
                        nu=2*sum(W[i][k]*W[i][a] for i in range(r))
                        check(nu*nu<=4*t*(1-t))
# sharp planar contrast for rational rotation coordinates, and two role rank-one witnesses
for p in range(2,12):
    for f in range(p+1,20):
        for k in range(1,6):
            lam=F(f-p,(p+1)*(f-1))*(1-F(1,p**(2*k)))
            # In basis (u, residual), Gram diag(1,lam*(1-lam)).
            d=lam*(1-lam)
            P=[[F(1),F(0)],[F(0),F(0)]]
            Q=[[lam,d],[F(1),1-lam]]
            R=[[2*Q[i][j]-F(i==j) for j in range(2)] for i in range(2)]
            check(mul(R,R)==eye(2))
            C=[[mul(P,Q)[i][j]-mul(Q,P)[i][j] for j in range(2)] for i in range(2)]
            check(rank(C)==2)
            check(C[0][1]**2/d==d and C[1][0]**2*d==d)
            for q in (p,f):
                lq=F(q-1,q**3)
                check(lam>=lq and 4*d>=4*lq*(1-lq))
print(f'PASS {count} exact rational checks (finite comparison only)')
