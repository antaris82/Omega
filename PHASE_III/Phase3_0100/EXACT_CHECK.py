#!/usr/bin/env python3
"""Independent finite rational models; not a Lean or physical detector test."""
from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(100); counts={}
def check(k,b):
    assert b,k
    counts[k]=counts.get(k,0)+1

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def sub(a,b): return tuple(x-y for x,y in zip(a,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def sq(a): return dot(a,a)
def mv(A,x): return tuple(dot(r,x) for r in A)
def tr(A): return tuple(zip(*A))
def mm(A,B): return tuple(tuple(dot(r,c) for c in tr(B)) for r in A)
def ma(A,B): return tuple(add(r,s) for r,s in zip(A,B))
def ms(A,B): return tuple(sub(r,s) for r,s in zip(A,B))
def outer(v): return tuple(tuple(x*y for y in v) for x in v)
I=((F(1),F(0)),(F(0),F(1))); Z=((F(0),F(0)),)*2
unit=[(F(1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(-12,13)),(F(-3,5),F(4,5))]
ps=[I,Z]+[outer(v) for v in unit]
vs=unit+[(F(x,3),F(y,7)) for x,y in product(range(-3,4),repeat=2)]
for P,Q in product(ps,repeat=2):
    K=(ms(I,Q),mm(ms(I,P),Q),mm(P,Q)); E=tuple(mm(tr(k),k) for k in K)
    check('effect completeness',ma(E[0],ma(E[1],E[2]))==I)
    check('selfadjoint effects',all(tr(e)==e for e in E))
    for u in vs:
        w=tuple(sq(mv(k,u)) for k in K)
        check('positive response budget',min(w)>=0 and sum(w)==sq(u))
        check('effect evaluation',w==tuple(dot(u,mv(e,u)) for e in E))
        if P==Q: check('zero middle',w[1]==0)
    for u,v in product(unit,repeat=2):
        a=tuple(sq(mv(k,u)) for k in K); b=tuple(sq(mv(k,v)) for k in K)
        tv=sum(abs(x-y) for x,y in zip(a,b))/2
        check('TV squared',tv*tv<=sq(sub(u,v)))
        t=F(2,7); rho=ma(tuple(tuple(t*x for x in r) for r in outer(u)),tuple(tuple((1-t)*x for x in r) for r in outer(v)))
        check('affine mixture',tuple(sum(mm(rho,e)[j][j] for j in range(2)) for e in E)==tuple(t*x+(1-t)*y for x,y in zip(a,b)))
P=outer(unit[2]);Q=outer(unit[0]);u=unit[0]
read=lambda P,Q: (sq(mv(ms(I,Q),u)),sq(mv(mm(ms(I,P),Q),u)),sq(mv(mm(P,Q),u)))
check('order witness',read(P,Q)==(0,F(16,25),F(9,25)) and read(P,Q)!=read(Q,P))
for q in range(2,9):
    frame=[[F(1) if j==c else F(-1,q-1) for j in range(q)] for c in range(q)]
    for _ in range(100):
        a=[F(rng.randint(-9,9),rng.randint(1,9)) for _ in range(q-1)];a.append(-sum(a))
        check('balanced frame',all(F(q-1,q)*sum(a[c]*frame[c][j] for c in range(q))==a[j] for j in range(q)))
    for N in range(1,9):
        z=sum(F(1,(q-1)*q**n) for n in range(N));check('inverse square trace tail',z==F(q,(q-1)**2)*(1-F(1,q**N)))
for k,r,x,p in product([F(-3,7),F(0),F(1,2),F(2)], [F(0),F(1),F(7,3),F(18)], range(-3,4),range(-3,4)):
    def step(k,x,p):
        d=1+k*k*r; a=(1-k*k*r)/d;b=2*k/d
        return a*x+b*p,a*p-r*b*x
    y,z=step(k,x,p);check('wave inverse',step(-k,y,z)==(x,p));check('wave energy',z*z+r*y*y==p*p+r*x*x)
for _ in range(100):
    a=[F(rng.randint(0,20)) for _ in range(8)];s=sum(a)
    if s==0: continue
    a=[x/s for x in a];r=sum(a[3:]);loss=r*r-sum(x*x for x in a[3:]);check('linear entropy tail',0<=loss<=r*r)
for k,v in sorted(counts.items()):print(f'PASS {k}: {v}')
print('PASS total exact finite-model assertions:',sum(counts.values()))
