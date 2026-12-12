from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import sympy as S
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'RESEARCH_R228_P55_CLASSIFICATION'))
from R228_IndependentDirichlet import project

def m(w):
    for i,c in enumerate(w):
        if c >= 2: return i
    return len(w)

def mode(t,w):
    if w[:len(t)] != t or len(w)==len(t): return F(0)
    u=w[len(t):]
    sign=1 if u[0]==0 else -1
    return sign*(1-F(1,2**m(u))) if m(u)>0 else F(0)

# Independent direct evaluation of the actual binary profile at arbitrary paths,
# including nonbinary continuations. No compression matrix is used here.
word_count=0
for k in range(1,6):
    for path in product(range(2),repeat=k):
        for i in range(k):
            a=F(1 if path[i]==0 else -1,2**(k-i))
            for n in range(5):
                for w in product(range(4),repeat=n):
                    assert mode(path[:i],path+w)-mode(path[:i],path)==a*(1-F(1,2**m(w)))
                    word_count+=1
print('EXACT signed pinned ancestor inputs:',word_count)

# Evaluate the host-proved q-lift formula, then compute actual edge drops,
# rather than assigning the Gram matrix or its eigenvalue.
energy_layers=0
for q in range(3,9):
    C=F(1,2*(q-1))
    H=lambda w: F(1,2)*(1-F(1,2**m(w)))+C*F(1,q**len(w))
    total=F(0)
    for n in range(5):
        e=sum(((H(w+(c,))-H(w))**2 for w in product(range(q),repeat=n) for c in range(q)),F(0))
        assert e==F(1,8)*F(1,2**n)-F(1,4*q)*F(1,q**n)
        total+=e; energy_layers+=1
    tail=F(1,4)*F(1,2**5)-F(1,4*(q-1))*F(1,q**5)
    assert total+tail==F(q-2,4*(q-1))
print('EXACT q-profile edge energy:',energy_layers,'layers and geometric tails')

# Independent finite-cut free-root Dirichlet elimination.
# Ancestor coordinates are finite-energy-normalized by their finite Gram matrix,
# not identified with the infinite orthonormal coordinates.
count=0
for q in (3,4,6):
    for path in ((0,), (1,0), (0,1,1)):
        k=len(path); N=k+2
        Vs=[]; G=[]
        for i in range(k):
            U=project(2,N-i,path[:i],lambda w: F(1 if w[len(path[:i])]==0 else -1))
            V=project(q,N-k,path,U)
            Vs.append(V)
            G.append(sum(((U(path[:i]+w+(c,))-U(path[:i]+w))**2
                          for n in range(N-i) for w in product(range(2),repeat=n) for c in range(2)),F(0)))
        B=S.Matrix(k,k,lambda i,j: sum(((Vs[i](path+w+(c,))-Vs[i](path+w))*(Vs[j](path+w+(c,))-Vs[j](path+w))
                          for n in range(N-k) for w in product(range(q),repeat=n) for c in range(q)),F(0)))
        assert B.rank()==1 and all(B[i,i]>0 for i in range(k))
        A=S.diag(*[1/g for g in G])*B
        assert A.rank()==1 and A*A==A.trace()*A
        count+=1
print('EXACT independent finite Dirichlet Gram/compression:',count,'mixed path cases, rank one; not an infinite-limit proof')
# Ideal matrix and orientation: signed vs unsigned coordinates, k=2 special case.
a=S.Matrix([S.Rational(1,4),S.Rational(1,2)])
A=S.Rational(4,5)*a*a.T
assert A==S.Matrix([[S.Rational(1,20),S.Rational(1,10)],[S.Rational(1,10),S.Rational(1,5)]])
assert A*a==S.Rational(1,4)*a
assert A*S.Matrix([2,-1])==S.zeros(2,1)
D=S.diag(-1,1)
assert D*A*D!=A and (D*A*D).trace()==A.trace()
print('EXACT senary matrix, zero direction and orientation countercheck')
