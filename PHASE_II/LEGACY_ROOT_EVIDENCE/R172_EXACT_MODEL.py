from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt
checks=0
rectangles=0
orientations=0
rational_rectangles=0

def check(c):
    global checks
    assert c
    checks+=1

def bracket(q, steps=48):
    assert q>0
    if q>1:
        x,y=bracket(1/q,steps)
        return q*x,q*y
    x,y=q,F(1)
    for n in range(steps+1):
        check(q<=x<=y<=1)
        check(x*x<=q<=y*y)
        check(y-x<=F(1,2**n))
        check(q-x*x<=F(2,2**n))
        if n==steps: break
        w=(x+y)/2
        if w*w<=q: x=w
        else: y=w
    return x,y

def ratroot(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    return F(a,b) if a*a==q.numerator and b*b==q.denominator else None

def weights(b,c): return F(b,b+1),F(c,c+1)
def residual(a,m): return a*(1-a*m)

def signs(I): return [I,(-I[1],-I[0])]
def scale(I,a): return (I[0]*a,I[1]*a) if a>=0 else (I[1]*a,I[0]*a)
def sub_from(a,I): return a-I[1],a-I[0]
def excludes_zero(I): return I[0]>0 or I[1]<0

from functools import lru_cache
@lru_cache(None)
def sqrt_interval(q):
    I=bracket(q)
    check(I[0]>0 and I[0]*I[0]<=q<=I[1]*I[1])
    return I

# Independent interval proof of nonzero factors for every sign, no floating-point arithmetic.
for (b,B),(c,C) in product(combinations(range(1,11),2),repeat=2):
    a,z=weights(b,B); m,n=weights(c,C)
    k2=residual(a,m)/residual(z,m)
    l2=residual(m,z)/residual(n,z)
    kI,lI=sqrt_interval(k2),sqrt_interval(l2)
    for Ki,Li in product(signs(kI),signs(lI)):
        g=sub_from(a,scale(Ki,z))
        h=sub_from(1-z*m,scale(Li,1-z*n))
        check(excludes_zero(g));check(excludes_zero(h))
        orientations+=1
    rectangles+=1

# Actual finite edge modes; independent rational direct projections for both old witnesses.
def dot(x,y):return sum((a*b for a,b in zip(x,y)), F(0))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scl(k,x):return tuple(k*a for a in x)

def modes(B,C):
    size=1+B+C
    e=tuple(F(i==0) for i in range(size))
    def mode(sign):
        s=tuple(F(sign.get(i,0)) for i in range(size))
        return sub(e,scl(dot(e,s)/dot(s,s),s))
    def left(b):return mode({0:1,1:-1,**{i:1 for i in range(2,b+1)}})
    def right(c):return mode({0:-1,**{i:1 for i in range(B+1,B+c+1)}})
    return left,right

def transfer(U,A,B,D,k):
    X=sub(A,scl(dot(A,B)/dot(B,B),B));Y=sub(D,scl(dot(D,B)/dot(B,B),B))
    check(dot(X,B)==dot(Y,B)==0)
    check(dot(X,X)==k*k*dot(Y,Y))
    return add(scl(dot(U,B)/dot(B,B),B),scl(k*dot(U,X)/dot(X,X),Y))

for b,B,c,C in [(1,6,1,25),(5,49,5,49)]:
    A,A1=modes(B,C)[0](b),modes(B,C)[0](B)
    l,r=modes(B,C); A,A1=l(b),l(B);M,M1=r(c),r(C)
    a,z=weights(b,B);m,n=weights(c,C)
    ks=[ratroot(residual(a,m)/residual(z,m)),ratroot(residual(m,z)/residual(n,z)),ratroot(residual(m,a)/residual(n,a)),ratroot(residual(a,n)/residual(z,n))]
    check(all(k is not None for k in ks))
    for sk,sl,sq,st in product([-1,1],repeat=4):
        k,l,q,t=[s*v for s,v in zip((sk,sl,sq,st),ks)]
        LR=transfer(transfer(A,A,M,A1,k),M,A1,M1,l)
        RL=transfer(transfer(A,M,A,M1,q),A,M1,A1,t)
        g=a-z*k
        check(LR==add(scl(k+m*g-n*l*g,A1),scl(l*g,M1)))
        check(RL==add(scl(t,A1),scl(a-z*t,M1)))
        check(LR!=RL)
        check(dot(LR,LR)==dot(A,A)==dot(RL,RL))
        check(g*(1-z*m-l*(1-z*n))==(a-z*(k+m*g-n*l*g))-l*g)
    rational_rectangles+=1
print('R172 exact model PASS',checks,'assertions;',rectangles,'rectangles;',orientations,'sign pairs;',rational_rectangles,'rational edge-model rectangles (all 16 sign quadruples);',sqrt_interval.cache_info().currsize,'distinct radicands')
