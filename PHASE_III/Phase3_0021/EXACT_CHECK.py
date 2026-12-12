from fractions import Fraction as F
from itertools import product
from random import Random
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def scale(a,s):return [[s*x for x in r] for r in a]
def mat(n):return [[F(0) for _ in range(n)] for _ in range(n)]
def diag(d):return [[x if i==j else F(0) for j in range(len(d))] for i,x in enumerate(d)]
def adj(a,d):return [[a[j][i]*d[j]/d[i] for j in range(len(d))] for i in range(len(d))]
def skew(n,i,j,s=1):
    a=mat(n);a[j][i]=F(s);a[i][j]=-F(s);return a
def assemble(n,pairs):
    a=mat(n)
    for i,j in pairs:a=add(a,skew(n,i,j))
    return a
rng=Random(321)
for n in range(1,17):
    L=[];pending=None
    for k in range(n+1):
        if k:
            j=k-1
            if pending is None:pending=j
            else:L.insert(0,(pending,j));pending=None
        # Independent direct row representation of old expression
        ref=mat(n)
        for i in range(k-k%2):ref[i][i^1]=F(1 if i%2 else -1)
        a=assemble(n,L)
        check(a==ref);check(mul(a,a)==diag([F(-int(i<k-k%2)) for i in range(n)]));check(pending==(k-1 if k%2 else None))
        if k%2==0 and k:check(a[k-1][k-2]==1)
    for b in (0,2,7):
        p=b+2;N=1+F(1,p*p); C=N*N*F((p-1)**2,p*p)
        weights=[C/F((p+i-1)*(p+i)) for i in range(n)]; d=weights+[N-sum(weights)]
        check(d[-1]>0);check(sum(d)==N)
        B=[[q/N for q in d] for _ in d]
        check(mul(B,B)==B);check(adj(B,d)==B)
        for i in range(n):
            for j in range(i+1,n):
                f=diag([F(k==i) for k in range(n+1)]);g=diag([F(k==j) for k in range(n+1)])
                Cij=scale(add(mul(mul(g,B),f),scale(mul(mul(f,B),g),-1)),N)
                check(Cij[j][i]*d[j]==d[i]*d[j]);check(Cij[i][j]*d[i]==-d[i]*d[j]);check(adj(Cij,d)==scale(Cij,-1))
                check(mul(Cij,Cij)==scale(add(f,g),-d[i]*d[j]))
for m in range(1,7):
    n=2*m; J=assemble(n,[(i,i+1) for i in range(0,n,2)])
    for a in product((-1,1),repeat=m):
        A=mat(n)
        for k,s in enumerate(a):A=add(A,skew(n,2*k,2*k+1,s))
        check([[x*x for x in r] for r in A]==[[x*x for x in r] for r in J]);check(mul(A,A)==diag([F(-1)]*n))
        check(mul(adj(A,[F(1)]*n),A)==diag([F(1)]*n))
        for _ in range(4):
            v=[F(rng.randint(-8,8),5) for i in range(n)];w=[sum(x*y for x,y in zip(r,v)) for r in A]
            for k,s in enumerate(a):check(w[2*k]==-s*v[2*k+1] and w[2*k+1]==s*v[2*k])
# Actual ordered generators on a four-direction model allow delayed pairing as well.
J=assemble(4,[(0,1),(2,3)]);K=assemble(4,[(0,2),(1,3)])
check(J!=K);check(mul(K,K)==diag([F(-1)]*4));check(K[2][0]==1 and K[3][1]==1)
# Two consecutive saturated arrows are inconsistent with skew contraction.
A=add(skew(3,0,1),skew(3,1,2));check(sum(r[1]**2 for r in A)==2)
print(f'PASS {checks} exact rational assertions; finite reference model, not Lean or global Omega')
