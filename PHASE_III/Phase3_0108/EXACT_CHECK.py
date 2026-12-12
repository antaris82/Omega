"""Exact rational certificates for a derived finite commutator energy.
Not a Lean test or a proof of an infinite resistance-form limit.
"""
from fractions import Fraction as F
from itertools import product, combinations
nchecks=0
def check(x):
    global nchecks
    assert x
    nchecks+=1

def zero(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def inv(A):
    n=len(A)
    M=[list(r)+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for i in range(n):
        k=next(k for k in range(i,n) if M[k][i])
        M[i],M[k]=M[k],M[i]
        a=M[i][i]; M[i]=[x/a for x in M[i]]
        for k in range(n):
            if k!=i:
                a=M[k][i];M[k]=[x-a*y for x,y in zip(M[k],M[i])]
    B=[r[n:] for r in M]
    check(mul(A,B)==[[F(i==j) for j in range(n)] for i in range(n)])
    return B

def words(p,N):return [w for k in range(N) for w in product(range(p),repeat=k)]
def C(p,f):return F((p-1)*(f-p),p*p*(f-1))
def pref(u,v):return len(u)<=len(v) and v[:len(u)]==u

def weights_formula(p,f,N):
    ws=words(p,N);W=zero(len(ws),len(ws))
    for i,j in combinations(range(len(ws)),2):
        u,v=ws[i],ws[j]
        if len(u)<len(v) and pref(u,v):
            W[i][j]=W[j][i]=C(p,f)**2*F(p)**(1-2*(len(v)-len(u)))*(1-F(p)**(-3*(N-len(v))))/(1-F(p)**(-3))
    return ws,W

def weights_count(p,f,N):
    # Sum squared HS block-entry norms from the actual ancestor readouts.
    # Each child evaluation is unit, so its rank-one outer product has HS norm one.
    ws=words(p,N); idx={w:i for i,w in enumerate(ws)};W=zero(len(ws),len(ws))
    for k in range(2,N+1):
        for w in product(range(p),repeat=k):
            for i,j in combinations(range(k),2):
                a,b=idx[w[:i]],idx[w[:j]]
                W[a][b]+=(C(p,f)*F(p)**(-(k-i-1)-(k-j-1)))**2
                W[b][a]=W[a][b]
    return ws,W

def lap(W):return [[(sum(row) if i==j else -v) for j,v in enumerate(row)] for i,row in enumerate(W)]
def trace(L,k):
    A=[r[:k] for r in L[:k]];B=[r[k:] for r in L[:k]]
    D=[r[k:] for r in L[k:]];E=[r[:k] for r in L[k:]]
    K=mul(mul(B,inv(D)),E)
    return [[x-y for x,y in zip(a,b)] for a,b in zip(A,K)]

for p in range(2,6):
    for f in range(p+1,p+4):
        for N in range(2,5):
            ws,W=weights_formula(p,f,N);v,V=weights_count(p,f,N)
            check(ws==v)
            for i in range(len(ws)):
                for j in range(len(ws)):check(W[i][j]==V[i][j])
                check(sum(W[i])<=C(p,f)**2*p/(1-F(p)**(-3))*(F(1,p-1)+F(1,p*p-1)))
# Actual binary/ternary finite compressions, forward-word convention.
ws=words(2,3); idx={w:i for i,w in enumerate(ws)};W=zero(len(ws),len(ws))
for m in (2,3):
    for w in product(range(2),repeat=m):
        a=[(-1)**w[len(u)]*F(2)**(-(m-len(u)-1)) if len(u)<m and pref(u,w) else F(0) for u in ws]
        A=[[C(2,3)*a[i]*a[j]+F(i==j and pref(w,ws[i])) for j in range(len(ws))] for i in range(len(ws))]
        # Cross-check the commutator energy on two nonconstant finite functions.
        for x in ([F(i) for i in range(len(ws))],[F((-1)**i,i+1) for i in range(len(ws))]):
            hs=sum((A[i][j]*(x[j]-x[i]))**2 for i in range(len(ws)) for j in range(len(ws)))/2
            check(hs==sum(A[i][j]**2*(x[j]-x[i])**2 for i,j in combinations(range(len(ws)),2)))
        for i,j in combinations(range(len(ws)),2):W[i][j]+=A[i][j]**2;W[j][i]=W[i][j]
check(W==weights_formula(2,3,3)[1])
L=lap(W);G=inv([r[:-1] for r in L[:-1]]);G=[r+[F(0)] for r in G]+[[F(0)]*len(ws)]
R=lambda i,j:G[i][i]+G[j][j]-2*G[i][j]
a,b,c,d=map(idx.get,[(),(0,),(0,0),(0,1)])
sums=[R(a,b)+R(c,d),R(a,c)+R(b,d),R(a,d)+R(b,c)]
check(sums==[F(88064,305),F(79872,305),F(79872,305)])
check((sums[0]-sums[1])/4==F(2048,305))
print('derived commutator resistance quartet:', ', '.join(map(str,sums)))
for N,expected in [(3,{F(61,40)}),(4,{F(1597,1512),F(253,168)})]:
    _,W=weights_formula(2,3,N);v,V=weights_formula(2,3,N-1)
    S=trace(lap(W),len(v));K=lap(V)
    check(all(sum(r)==0 for r in S))
    check(all(S[i][j]==0 for i,j in combinations(range(len(v)),2) if K[i][j]==0))
    ratios={S[i][j]/K[i][j] for i,j in combinations(range(len(v)),2) if K[i][j]}
    check(ratios==expected)
    print('trace ratio',N,'to',N-1,':',', '.join(map(str,sorted(ratios))))
# One actual lateral two-step amplitude, through the root shell.
check(C(2,3)*F(1,2)*(-C(2,3)*F(1,2))==-F(1,256))
# General Riesz/innovation certificate for normalized geometric Gram.
for p in range(2,13):
    for step in (1,2,3):
        rho=F(p)**(-step)
        for n in range(2,17):
            G=[[rho**abs(i-j) for j in range(n)] for i in range(n)]
            D=zero(n,n)
            for i in range(n):
                D[i][i]=1 if i in (0,n-1) else 1+rho*rho
                if i:D[i][i-1]=D[i-1][i]=-rho
            check(mul(D,G)==[[F(i==j)*(1-rho*rho) for j in range(n)] for i in range(n)])
            for i,j in product(range(1,n),repeat=2):
                check(G[i][j]-rho*G[i-1][j]-rho*G[i][j-1]+rho*rho*G[i-1][j-1]==F(i==j)*(1-rho*rho))
            check(all(sum(abs(x) for x in r)<=(1+rho)/(1-rho) for r in G))
print('PASS',nchecks,'exact rational assertions')
