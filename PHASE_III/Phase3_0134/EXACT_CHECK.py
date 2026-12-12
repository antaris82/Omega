"""Exact rational matrix checks; finite comparison models, not Omega or kernel evidence."""
from fractions import Fraction as F
from itertools import product

def mat(n, f): return tuple(tuple(F(f(i,j)) for j in range(n)) for i in range(n))
def mul(a,b): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)
def tr(a): return tuple(zip(*a))
def add(a,b): return tuple(tuple(x+y for x,y in zip(r,s)) for r,s in zip(a,b))
def neg(a): return tuple(tuple(-x for x in r) for r in a)
def sub(a,b): return add(a,neg(b))
def trace(a): return sum(a[i][i] for i in range(len(a)))
def powm(a,k):
    z=mat(len(a),lambda i,j:i==j)
    for _ in range(k): z=mul(a,z)
    return z

def vector(x): return tuple((F(v),) for v in x)
def density(x): return mul(x,tr(x))
def pair(x,y): return mul(tr(x),y)[0][0]
def scale(a,s): return tuple(tuple(x*s for x in r) for r in a)

def rot(n,i,j,c,s):
    return mat(n,lambda k,l: c if k==l and k in (i,j) else -s if (k,l)==(i,j) else s if (k,l)==(j,i) else int(k==l))

n=4; I=mat(n,lambda i,j:i==j); P=mat(n,lambda i,j:i==j and i>=2); Q=sub(I,P)
U=mul(rot(n,0,2,F(3,5),F(4,5)),rot(n,1,3,F(5,13),F(12,13)))
assert mul(tr(U),U)==I
A=mul(P,mul(U,P)); B=mul(P,mul(U,Q)); C=mul(Q,mul(U,P)); D=mul(Q,mul(U,Q))
assert C!=mat(n,lambda i,j:0)
K=sub(scale(I,2),add(U,tr(U)))
count=0
for vals in product(range(-1,2), repeat=n):
    x=vector(vals); rho=density(x); y=mul(U,x); ry=mul(U,mul(rho,tr(U)))
    assert density(y)==ry and trace(rho)==trace(ry)
    assert trace(mul(P,rho))==pair(mul(P,x),mul(P,x))
    assert trace(mul(P,mul(rho,P)))+trace(mul(Q,rho))==trace(rho)
    assert pair(x,mul(K,x))==pair(sub(y,x),sub(y,x))
    aa=mul(P,x); bb=mul(Q,x)
    for t in range(6):
        x_t=mul(powm(U,t),x); at=mul(P,x_t)
        rhs=add(mul(A,at),mul(B,mul(powm(D,t),bb)))
        for j in range(t): rhs=add(rhs,mul(B,mul(powm(D,t-1-j),mul(C,mul(P,mul(powm(U,j),x))))))
        assert rhs==mul(P,mul(U,x_t))
        # Symmetric discrete wave along either oriented orbit.
        assert add(mul(U,x_t),mul(tr(U),x_t))==sub(scale(x_t,2),mul(K,x_t))
        count+=1
print('PASS rational density, complement memory and wave checks (vector-step cases):',count)
# Finite cycle only: test before wrap, no claim of an invariant infinite sector.
count=0
for m in range(4,25):
    n=2*m
    def shift(v): return v[-1:]+v[:-1]
    def read(v): return sum(t*t for t in v[m:])
    x=tuple(F(i==m-1) for i in range(n)); y=tuple(F(i==m-2) for i in range(n))
    assert x[m:]==y[m:]
    assert read(shift(x))==1 and read(shift(y))==0
    for k in range(1,m+1):
        x=shift(x)
        assert read(x)==1
        count+=1
    assert read(shift(x))==0
print('PASS finite-cycle pre-wrap capture checks:',count)
print('LIMIT: finite cycles recur; no evidence here for infinite-rank, Fredholm, GNS type, or KMS conclusions.')
