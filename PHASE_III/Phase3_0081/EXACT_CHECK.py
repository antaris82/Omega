#!/usr/bin/env python3
from fractions import Fraction as F
from itertools import product
from random import Random

checks = 0
def check(x):
    global checks
    assert x
    checks += 1

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

rng=Random(81)
for _ in range(240):
    # Construct orthogonal vectors without assuming a projection algorithm.
    a,b,c=(F(rng.randint(-9,9),rng.randint(1,9)) for _ in range(3))
    u=(a,b,F(0)); v=(-b*c,a*c,F(rng.randint(-9,9),7))
    check(dot(u,v)==0)
    w=tuple(x+y for x,y in zip(u,v))
    check(dot(w,w)==dot(u,u)+dot(v,v))
    check(dot(w,w)>=dot(u,u))
    check((dot(w,w)==dot(u,u))==(all(x==0 for x in v)))

# Finite selected co-moving potentials, evaluated by first exit, not by a
# presupposed projection. Rebase at the root and inspect the boundary offset.
def pot(w, A, moves):
    # Along a selected word only its own centre contributes. On a side cone
    # the potential is that of its last selected ancestor.
    i=next((i for i,x in enumerate(w) if x not in A),len(w))
    return sum(x for v,x in moves if v==w[:i])
for t in range(2,5):
    B=set(range(t))
    for q in range(2,t+1):
        A=set(range(q))
        for _ in range(12):
            moves=[(tuple(rng.randrange(t) for _ in range(rng.randrange(4))),F(rng.randint(-6,6),rng.randint(1,6))) for j in range(12)]
            offset=-pot((),B,moves)
            for w in product(A,repeat=4):
                check(pot(w,B,moves)-pot((),B,moves)==offset)
        if q<t:
            # Reverse inclusion is false even for one root move.
            moves=[((),F(1))]
            g=[pot((i,)*4,A,moves) for i in range(t)]
            m=sum(g)/t; s=F(1,t)
            check(m==F(t-q,t))
            check(len(set(g))==2)
            # Independent finite shell calculation and exact infinite tail.
            # All descendants of one first child have the same value.
            def value(i,n): return m+(g[i]-m)*(1-s**n)
            expected=(1-s)*F(q*(t-q),t)
            for H in range(1,9):
                total=sum(t**(n-1)*(value(i,n-1)-value(i,n))**2 for i in range(t) for n in range(1,H+1))
                check(total+expected*s**H==expected)
                check(total>0)
                for i in range(t):
                    # Kirchhoff at positive depth.
                    check((t+1)*value(i,H)==value(i,H-1)+t*value(i,H+1))
                check(sum(value(i,1) for i in range(t))==t*m)

# The rational scaling proof uses a finer dyadic tolerance for any scalar.
for a in [F(i,j) for i in range(-23,24) for j in range(1,10)]:
    K=a*a; n=0
    while 2**n<K: n+=1
    for k in range(8):
        check(K*F(1,2**(n+k))<=F(1,2**k))
print(f'PASS {checks} exact rational model assertions; no Lean kernel claim')
