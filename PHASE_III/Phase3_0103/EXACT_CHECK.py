#!/usr/bin/env python3
"""Independent exact reference models, not execution of the CNNA completion."""
from fractions import Fraction as F
from itertools import product
checks=0
def ck(b):
    global checks
    assert b
    checks+=1
def add(A,B):return tuple(tuple(a+b for a,b in zip(u,v)) for u,v in zip(A,B))
def mul(A,B):return tuple(tuple(sum(a*b for a,b in zip(u,v)) for v in zip(*B)) for u in A)
def neg(A):return tuple(tuple(-x for x in u) for u in A)
def tr(A):return tuple(zip(*A))
def gram(A):return mul(tr(A),A)
def scale(a,A):return tuple(tuple(a*x for x in u) for u in A)
I=((F(1),F(0)),(F(0),F(1)));Z=scale(0,I);P=((F(1),F(0)),(F(0),F(0)));R=add(I,neg(P))
# Rational Euclidean reflections and genuinely varying histories; arbitrary prefix C.
Ts=[]
for m in range(1,8):
    x=F(1-m*m,1+m*m);y=F(2*m,1+m*m)
    Q=((x*x,x*y),(x*y,y*y));T=mul(add(scale(2,P),neg(I)),add(scale(2,Q),neg(I)))
    ck(mul(Q,Q)==Q);ck(gram(T)==I);Ts.append(T)
for inds in product(range(len(Ts)),repeat=3):
    C=I;lost=Z
    for k in inds:
        T=Ts[k];K=mul(P,T);B=mul(R,T);a=mul(K,C);b=mul(B,C)
        ck(add(gram(a),gram(b))==gram(C))
        lost=add(lost,gram(b));C=a;ck(add(gram(C),lost)==I)
# Binary laminar projectors acting on finite orthonormal block coordinates plus exterior.
# The finite cutoff leaf mask includes the leaf block itself.
for depth in range(0,7):
    words=[w for n in range(depth+1) for w in product((0,1),repeat=n)];universe=words+[None]
    def mask(w):return {v for v in words if v[:len(w)]==w}
    atoms=[]
    for w in words:
        a=mask(w)-mask(w+(0,))-mask(w+(1,));ck(a=={w});atoms.append(a)
    ck(set.union(*atoms)==set(words));ck(sum(map(len,atoms))==len(words))
    for u,v in product(words,repeat=2):ck((v in mask(u))==(v[:len(u)]==u))
    for w in words:ck(None not in mask(w))
# Exact rational angle crossing. The sign-adjusted step matrix has metric diag(1,eta).
# Check the improved bound using the independent chord argument and every elementary step.
for q in range(2,121):
    l=F(q-1,q**3);eta=l*(1-l);c=1-2*l;x,y=F(1),F(0);first=None;high=None
    for n in range(1,2*q+1):
        X,Y=c*x-2*eta*y,2*x+c*y
        ck(X*X+eta*Y*Y==1);ck((X-x)**2+eta*(Y-y)**2==4*l)
        e=eta*Y*Y
        if 4*n<=q:ck(e<=F(1,4))
        if e>=F(1,2) and first is None:first=n
        if e>=1-l and high is None:high=n
        if x>0 and X<=0:ck(min(x*x,X*X)<=l)
        x,y=X,Y
    ck(first is not None and first<=2*q);ck(high is not None and high<=2*q)
# No inference of physical events or continuum completeness from the model.
print(f'PASS {checks} exact rational/integer reference-model assertions')
