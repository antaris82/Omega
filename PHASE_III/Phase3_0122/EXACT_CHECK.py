#!/usr/bin/env python3
"""Exact rational comparison checks; not a Lean kernel test."""
from fractions import Fraction as Q
from random import Random
import sympy as s
rng=Random(122)
checks=0
def check(a):
    global checks
    assert a
    checks+=1
for dim in range(2,7):
    for i in range(20):
        def proj():
            v=s.Matrix([rng.randrange(-5,6) for _ in range(dim)])
            if v==s.zeros(dim,1):v[0]=1
            return v*v.T/(v.dot(v))
        E,F=proj(),proj(); I=s.eye(dim); V=-(I-2*F)*(I-2*E); W=-(I-2*E)*(I-2*F); A=E*F*E; B=E*F*(I-E)
        check(V*W==I);check(W*V==I);check(V.T==W);check(E*(V+W)==2*E-4*A);check(B*B.T==A-A*A)
        z=s.Matrix([rng.randrange(-4,5) for _ in range(dim)])
        x=E*z; h=(I-E)*z
        check(E*V*z==(I-2*A)*x+2*B*h);check(E*W*z==(I-2*A)*x-2*B*h)
        prev=E*W*z;curr=x; zn=z
        def energy(x,y):
            return (y-x).dot(y-x)+4*x.dot(A*y)
        for k in range(5):
            zn=V*zn; nxt=E*zn
            check(nxt-2*curr+prev==-4*A*curr);check(energy(curr,nxt)==energy(prev,curr));check(energy(curr,nxt)==(nxt-curr).dot((I-A)*(nxt-curr))+(nxt+curr).dot(A*(nxt+curr)));check(energy(curr,nxt)>=0)
            prev,curr=curr,nxt
for l in range(-12,13):
    for m in range(-12,13):
        for N in (13,20,30):
            e=sum(Q(1,2**(l-n+1))*Q(1,2**(m-n+1)) for n in range(-N,min(l,m)+1))
            exact=Q(1,3)*Q(1,2**abs(l-m))
            check(exact-e==Q(1,3)*Q(1,2**(l+m+2*N+2)))
            check(2*e-(l==m)==2*exact-(l==m)-2*(exact-e))
for j in range(12):
    for B in range(8):
        for ell in range(6):
            N=B+j+ell
            c=2**ell
            tail=Q(c*c,12*4**(N-B))
            check(tail<=Q(1,12*4**j))
            if j>=2:check(2*Q(1,2**j)+2*tail<=Q(1,2**(j-2)))
for i in range(1001):
    x=Q(i,1000)*2-1
    check((1+x)<=2*(5-4*x)**2*(4-3*x))
# Side projection tail bound on coordinate models, with finite explicit radius.
for _ in range(200):
    vals={j:Q(rng.randrange(-4,5),7) for j in range(-15,16)}
    cut=[j for j in vals if rng.randrange(3)==0]; radius=sum(abs(j) for j in cut)
    for n in (radius,radius+1,radius+3):
        m=n+5
        check(not any(n<abs(j)<=m for j in cut))
        check(sum(v*v for j,v in vals.items() if n<abs(j)<=m)<=sum(v*v for j,v in vals.items() if j not in cut))
print(f'PASS {checks} exact rational checks (comparison algebra and bounds; not Lean kernel tests)')
