#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
import random

checks = 0
def check(p):
    global checks
    assert p
    checks += 1

def eye(n):
    return [[F(i == j) for j in range(n)] for i in range(n)]
def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):
    return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def transpose(A):
    return list(map(list,zip(*A)))
def rank(A):
    A=[list(r) for r in A]; n=len(A); m=len(A[0]); k=0
    for j in range(m):
        piv=next((i for i in range(k,n) if A[i][j]),None)
        if piv is None: continue
        A[k],A[piv]=A[piv],A[k]; v=A[k][j]; A[k]=[x/v for x in A[k]]
        for i in range(k+1,n):
            c=A[i][j]
            if c:A[i]=[x-c*y for x,y in zip(A[i],A[k])]
        k+=1
        if k==n:break
    return k

def sq(x): return sum(t*t for t in x)
# Finite comparison: projections with rank-one partners have commutators of rank <= 2.
# Exact finite-dimensional witnesses for the general rank argument, not an Omega realization.
rng=random.Random(3105)
for m in range(1,6):
    d=2*m+1;n=2*d;I=eye(n);P=[[F(i==j and i<d) for j in range(n)] for i in range(n)]
    S=[[F(i==(j+d)%n) for j in range(n)] for i in range(n)]
    for _ in range(12):
        U=I
        for _ in range(m):
            v=[F(rng.randrange(-3,4)) for i in range(n)];v[0]=1; v[0]=F(v[0]); e=sq(v)
            Q=[[a*b/e for b in v] for a in v]
            check(mul(Q,Q)==Q);check(rank(sub(mul(P,Q),mul(Q,P)))<=2)
            R=sub(I,[[2*x for x in row] for row in Q]);U=mul(R,U)
        check(mul(transpose(U),U)==I)
        C=sub(mul(P,U),mul(U,P));check(rank(C)<=2*m)
        off=[r[:d] for r in U[d:]];check(rank(off)<d)
        # Construct a kernel witness orthogonal to all reflection normals in the visible block.
        # For this test use the off-block itself and perform elimination with a free variable.
        A=[r[:] for r in off]; piv=[];k=0
        for j in range(d):
            i=next((i for i in range(k,len(A)) if A[i][j]),None)
            if i is None:continue
            A[k],A[i]=A[i],A[k];v=A[k][j];A[k]=[x/v for x in A[k]]
            for i in range(len(A)):
                if i!=k:
                    v=A[i][j];A[i]=[x-v*y for x,y in zip(A[i],A[k])]
            piv.append(j);k+=1
        j=next(j for j in range(d) if j not in piv);x=[F(0)]*d;x[j]=1
        for i,jj in enumerate(piv):x[jj]=-A[i][j]
        x=x+[F(0)]*d
        ux=[sum(a*b for a,b in zip(r,x)) for r in U];sx=[sum(a*b for a,b in zip(r,x)) for r in S]
        check(sq(x)>0);check(sq(ux[d:])==0);check(sq(sx[:d])==0);check(sq([a-b for a,b in zip(ux,sx)])==2*sq(x))
# Infinite shift versus finite cyclic permutations on the integer labels.
for N in range(1,101):
    def cyc(j):return j+1 if -N<=j<N else -N if j==N else j
    check(len({cyc(j) for j in range(-N,N+1)})==2*N+1)
    for j in range(-N,N):check(cyc(j)==j+1)
    check(cyc(N+1)!=N+2)
# Uniform adjacent arity weight; the real plane can be described by a rational metric.
for q in range(2,501):
    lam=F(q-1,q**3);eta=lam*(1-lam);weight=4*eta
    check(0<weight<F(4,q*q));check(weight+(1-2*lam)**2==1)
    if q==3:check(weight==F(200,729))
# Weak coupling by depth: telescopic L1 bound for one partner per depth, exact overlap square.
for m in range(1,50):
    coeff=[F(1,2**j) for j in range(m)];check(coeff[-1]**2/sq(coeff)==F(3,4**m-1))
    for L in range(1,9):check(sum(F(1,2**j) for j in range(m,m+L))<F(1,2**(m-1)))
# Coherence is retained exactly by the three real observables, not by populations alone.
W=[[F(-3,5),F(4,5)],[F(4,5),F(3,5)]]
L=[[F(-7,25),F(-24,25)],[F(-24,25),F(7,25)]]
check(mul(W,W)==eye(2));check(mul(L,L)==eye(2))
for a,b,c in product(range(-4,5),repeat=3):
    rho=[[F(a),F(c)],[F(c),F(b)]];out=mul(mul(W,rho),W)
    z=F(a-b);x=F(2*c);check(out[0][0]-out[1][1]==L[0][0]*z+L[0][1]*x);check(2*out[0][1]==L[1][0]*z+L[1][1]*x)
print('PASS',checks,'exact rational comparison assertions')
