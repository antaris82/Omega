"""Finite rational witness models, not verification of the full Response theorem."""
from fractions import Fraction as F
from itertools import product

def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mul(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*b)] for row in a]
def rank(a):
    a=[row[:] for row in a]; r=0
    for j in range(len(a[0])):
        k=next((k for k in range(r,len(a)) if a[k][j]),None)
        if k is None: continue
        a[r],a[k]=a[k],a[r]; p=a[r][j];a[r]=[x/p for x in a[r]]
        for k in range(len(a)):
            if k!=r and a[k][j]:
                p=a[k][j]; a[k]=[x-p*y for x,y in zip(a[k],a[r])]
        r+=1
    return r

def reflection(n,i,j):
    # Householder with rational unit vector (3/5,4/5), crossing Q at one line.
    a=eye(2*n);u=[F(0)]*(2*n);u[i]=F(3,5);u[n+j]=F(4,5)
    return [[a[i][j]-2*u[i]*u[j] for j in range(2*n)] for i in range(2*n)]
n=3; gs=[reflection(n,i,j) for i in range(n) for j in range(n)];count=0
for k in range(4):
    for word in product(range(len(gs)),repeat=k):
        a=eye(2*n)
        for j in word:a=mul(gs[j],a)
        block=[row[n:] for row in a[:n]]
        assert rank(block)<=k
        count+=1
# sharpness: independent plane crossings give full rank k for k<=n
for k in range(n+1):
    a=eye(2*n)
    for i in range(k):a=mul(reflection(n,i,i),a)
    assert rank([row[n:] for row in a[:n]])==k
print(f'PASS {count} exact rational word models; projected rank <= crossings, sharp ranks 0..{n}.')
