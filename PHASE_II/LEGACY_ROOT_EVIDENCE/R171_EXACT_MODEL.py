from fractions import Fraction as F
from itertools import product
from math import isqrt

checks = 0
rational_steps = 0
steps = 0

def check(condition):
    global checks
    assert condition
    checks += 1

def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def scale(a,x): return tuple(a*b for b in x)
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def norm(x): return dot(x,x)
def make_modes(bmax,cmax):
    # One shared directed edge, separate other incident edges. Each signed normal
    # includes precisely one incoming edge. Direct projection, not a Gram ansatz.
    n=1+bmax+cmax
    unit=tuple(F(i==0) for i in range(n))
    def mode(signs):
        normal=tuple(F(signs.get(i,0)) for i in range(n))
        return sub(unit,scale(dot(unit,normal)/norm(normal),normal))
    def left(b): return mode({0:1,1:-1,**{i:1 for i in range(2,b+1)}})
    def right(c): return mode({0:-1,**{i:1 for i in range(bmax+1,bmax+c+1)}})
    return left,right

def rational_sqrt(q):
    n,d=isqrt(q.numerator),isqrt(q.denominator)
    return F(n,d) if n*n==q.numerator and d*d==q.denominator else None

L,R=make_modes(10,10)
for old,new,fixed in product(range(1,11),repeat=3):
    if not old<new: continue
    for mode,other in [(L,R),(R,L)]:
        B=other(fixed); A=mode(old); D=mode(new)
        a,z,m=F(old,old+1),F(new,new+1),F(fixed,fixed+1)
        X=sub(A,scale(dot(A,B)/norm(B),B)); Y=sub(D,scale(dot(D,B)/norm(B),B))
        u,v,h=norm(X),norm(Y),dot(X,Y)
        check(norm(B)==m); check(dot(B,X)==0); check(dot(B,Y)==0)
        check(u==a*(1-a*m)); check(v==z*(1-z*m)); check(h==a*(1-z*m))
        check(u*v-h*h==a*(z-a)*(1-z*m)); check(u*v-h*h>0)
        # The source-target Gram matrix for (B,X,Y) is nonsingular, so
        # their two spans intersect in exactly the common first line.
        crossdet=norm(B)*(norm(X)*norm(Y)-dot(X,Y)**2)
        check(crossdet>0)
        check(h>0)
        # Projection is diag(1,h/v). Compare squared positive gains, no roots needed.
        check((h/v)**2*v/u < 1)
        k=rational_sqrt(u/v)
        if k is not None:
            rational_steps+=1
            check(k>0); check(k*k*v==u)
            check(h/(k*v)>0)
            for x,y in [(F(0),F(1)),(F(1),F(0)),(F(2,3),F(-7,5))]:
                U=add(scale(x,B),scale(y,X))
                V=add(scale(x,B),scale(k*y,Y))
                check(norm(U)==norm(V)); check(dot(U,B)==dot(V,B))
            # Negative choice is also an isometry fixing B, but reverses orientation.
            check(norm(scale(-k,Y))==u); check(-k<0)
        steps+=1
# Explicit check for the symmetric 5->49 configuration outside the small sweep.
L,R=make_modes(49,49)
for a,b,fix,k in [(5,49,5,F(25,21)),(5,49,49,F(125,63))]:
    for mode,other in [(L,R),(R,L)]:
        B=other(fix); A=mode(a); D=mode(b)
        X=sub(A,scale(dot(A,B)/norm(B),B)); Y=sub(D,scale(dot(D,B)/norm(B),B))
        check(norm(X)==k*k*norm(Y)); check(k>0); check(dot(X,Y)>0)
        check(norm(B)*(norm(X)*norm(Y)-dot(X,Y)**2)>0)
print('R171 exact model PASS',checks,'assertions;',steps,'nested marking steps;',rational_steps,'rational normalization steps in sweep; 4 concrete nonunary edges')
