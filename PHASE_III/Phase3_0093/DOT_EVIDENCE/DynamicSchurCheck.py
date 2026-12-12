from fractions import Fraction as Q
from itertools import product
from random import Random

checks=0
def eq(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
def tr(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in tr(B)] for row in A]
def scale(k,A): return [[k*x for x in row] for row in A]
def add(A,B): return [[a+b for a,b in zip(u,v)] for u,v in zip(A,B)]
def sub(A,B): return add(A,scale(-1,B))
def idn(n): return [[Q(i==j) for j in range(n)] for i in range(n)]
def block(A,i,j): return [[A[a][b] for b in j] for a in i]
def inverse(A):
    n=len(A)
    W=[a+b for a,b in zip(A,idn(n))]
    for i in range(n):
        k=next(k for k in range(i,n) if W[k][i])
        W[i],W[k]=W[k],W[i]
        W[i]=[x/W[i][i] for x in W[i]]
        for k in range(n):
            if k!=i: W[k]=[x-W[k][i]*y for x,y in zip(W[k],W[i])]
    return [w[n:] for w in W]

def lap(n,edges,diag):
    A=[[Q(i==j)*diag[i] for j in range(n)] for i in range(n)]
    for i,j,c in edges:
        A[i][i]+=c; A[j][j]+=c; A[i][j]-=c; A[j][i]-=c
    return A

def eliminate(A,B,I):
    W=[row[:] for row in A]
    active=set(range(len(A)))
    for k in I:
        act=sorted(active-{k})
        for i,j in product(act,repeat=2):
            W[i][j]-=W[i][k]*W[k][j]/W[k][k]
        active.remove(k)
    return block(W,B,B)

rng=Random(601)
val=lambda:Q(rng.randrange(1,10),rng.randrange(1,6))
for row in range(75):
    n=3+row%7
    size=1+row%(n-1)
    B=list(range(size)); I=list(range(size,n))
    ed=[(i,rng.randrange(i),val()) for i in range(1,n)]
    K=lap(n,ed,[Q(0)]*n)
    edM=[(i,rng.randrange(i),val()) for i in range(1,n)] if row%2 else []
    M=lap(n,edM,[val() for _ in range(n)])
    H=scale(-1,mul(inverse(block(K,I,I)),block(K,I,B)))
    E=idn(size)+H
    F=mul(block(M,I,range(n)),E)
    for s in (Q(1,25),Q(1),Q(9,4)):
        T=add(M,scale(s,K))
        direct=eliminate(T,B,I)
        correction=mul(tr(F),mul(inverse(block(T,I,I)),F))
        defect=sub(mul(tr(E),mul(T,E)),direct)
        for i,j in product(B,repeat=2):
            eq(defect[i][j],correction[i][j])
        x=[[Q(rng.randrange(-4,5))] for _ in B]
        eq(mul(tr(x),mul(defect,x))[0][0]>=0,True)

for b in range(2,10):
    B=list(range(b)); I=[b]
    K=lap(b+1,[(i,b,Q(1)) for i in B],[Q(0)]*(b+1))
    J=[[Q(1)]*b for _ in B]
    E=idn(b)+[[Q(1,b)]*b]
    for m,s in product((Q(1,5),Q(1),Q(3)),(Q(1,9),Q(1),Q(4))):
        M=lap(b+1,[],[Q(1)]*b+[m])
        T=add(M,scale(s,K))
        actual=eliminate(T,B,I)
        defect=sub(mul(tr(E),mul(T,E)),actual)
        eq(defect,scale(m*m/(b*b*(m+s*b)),J))
        contrast=[[Q(i==0)-Q(i==1)] for i in B]
        eq(mul(defect,contrast),[[Q(0)] for _ in B])
        w=[[Q(1)] for _ in B]+[[Q(-b)/m]]
        eq(mul(inverse(M),mul(K,w)),scale(1+Q(b)/m,w))

print(f'{checks} exact rational checks: 75 networks, 72 stars, several mass and step choices')
