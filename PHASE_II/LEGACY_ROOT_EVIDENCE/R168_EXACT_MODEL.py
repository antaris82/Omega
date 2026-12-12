from fractions import Fraction as F
from itertools import product
from collections import Counter
from math import isqrt
C=Counter()
def ck(k,x):
    assert x,(k,C[k])
    C[k]+=1
def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def scale(t,x): return tuple(t*a for a in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sub(x,y): return add(x,scale(-1,y))
def projector(n,ids,sgn):
    z=tuple(F(sgn.get(i,0)) for i in range(n))
    def P(x):
        return sub(tuple(x[i] if i in ids else F(0) for i in range(n)),scale(dot(z,x)/len(ids),z))
    return P

def model(b,c,d):
    # Independent construction with three incidence lists. Edges 0 and 1 are the shared edges.
    l=[0]+list(range(2,b+2)); m=[0,1]+list(range(b+2,b+c+1)); r=[1]+list(range(b+c+1,b+c+d+1)); n=b+c+d+1
    P=projector(n,l,{i:-1 if i==2 else 1 for i in l})
    Q=projector(n,m,{i:-1 if i==0 else 1 for i in m})
    R=projector(n,r,{i:-1 if i==1 else 1 for i in r})
    e=tuple(F(i==0) for i in range(n)); f=tuple(F(i==1) for i in range(n))
    return P,Q,R,e,f

conformal=[]; rational_polar=[]
for b,c,d in product(range(1,11),repeat=3):
    P,Q,R,e,f=model(b,c,d)
    A,B,C0,D=P(e),Q(e),Q(f),R(f)
    a,m,z,h=F(b,b+1),F(c,c+1),F(d,d+1),F(1,c+1)
    l,k=a*m,m*z
    X,Y=sub(A,scale(a,B)),sub(D,scale(z,C0))
    u,n=a*(1-l),z*(1-k)
    ck('norms',dot(B,B)==dot(C0,C0)==m and dot(X,X)==u and dot(Y,Y)==n and min(m,u,n)>0)
    ck('orthogonality',dot(B,X)==dot(C0,Y)==0)
    ck('cross_diagonal',tuple(dot(s,t) for s,t in product((B,X),(C0,Y)))==(h,F(0),F(0),-a*z*h))
    Pi=lambda v:add(scale(dot(v,C0)/m,C0),scale(dot(v,Y)/n,Y))
    ck('projection_coeff',Pi(B)==scale(h/m,C0) and Pi(X)==scale(-a*z*h/n,Y))
    ck('projection_invertible',h>0 and a*z*h>0)
    s1=dot(Pi(B),Pi(B))/dot(B,B); s2=dot(Pi(X),Pi(X))/dot(X,X)
    ck('gains',s1==F(1,c*c) and s2==a*z*h*h/((1-l)*(1-k)))
    ck('criterion',(s1==s2)==(l+k==1))
    ck('cross_product_criterion',(h*h*u*n==(a*h*z)**2*m*m)==(l+k==1))
    if s1==s2:
        conformal.append((b,c,d))
        ck('conformal_factor',dot(scale(c,Pi(B)),scale(c,Pi(B)))==m and dot(scale(c,Pi(X)),scale(c,Pi(X)))==u)
    # Derived commutator action in the diagonal frames; confirms compatible orientation.
    K=lambda v:sub(P(Q(v)),Q(P(v)))
    K2=lambda v:sub(Q(R(v)),R(Q(v)))
    ck('source_skew',K(B)==scale(m,X) and K(X)==scale(-u,B))
    ck('target_skew',K2(C0)==scale(-m,Y) and K2(Y)==scale(n,C0))
    ratio=u/n
    p,q=isqrt(ratio.numerator),isqrt(ratio.denominator)
    if p*p==ratio.numerator and q*q==ratio.denominator:
        rational_polar.append((b,c,d)); r=F(p,q)
        for x,y in ((F(1),F(0)),(F(0),F(1)),(F(-2,3),F(5,7))):
            U=add(scale(x,B),scale(y,X)); V=add(scale(x,C0),scale(-r*y,Y))
            ck('rational_polar_isometry',dot(U,U)==dot(V,V))
        ck('polar_positive_factor',h/m>0 and a*z*h/n/r>0)
    if b==d:
        ck('equal_outer_rational',ratio==1)
        ck('equal_outer_isometry',dot(X,X)==dot(Y,Y) and dot(B,B)==dot(C0,C0))
# Exhaustive exact finite classification after the mathematical bound c<=6;
# use denominator x<=2c/(c-1) by symmetry and solve for z.
classified=set()
for c in range(2,7):
    r=F(c-1,c)
    for x in range(2, int(2/r)+1):
        delta=r-1/F(x)
        if delta<=0: continue
        zz=1/delta
        if zz.denominator==1 and zz>=x:
            classified.add((x-1,c,int(zz)-1)); classified.add((int(zz)-1,c,x-1))
expected={(1,3,5),(5,3,1),(2,3,2),(2,2,5),(5,2,2),(3,2,3),(1,4,3),(3,4,1),(1,6,2),(2,6,1)}
ck('all_integer_triples',classified==expected==set(conformal))
# Concrete R167 coordinates: bilinear energy, intertwining, inverse, not just diagonal energy.
for a,m in [(F(2,3),F(3,4)),(F(3,4),F(2,3))]:
    T=lambda x,y:(a*(x-y),a*(x+y))
    inv=lambda x,y:(m*(x+y),m*(y-x))
    J=lambda x,y:(-y,x)
    for x,y,s,t in product((F(0),F(1),F(-1,3),F(2)),repeat=4):
        ck('half_pair_isometry',m*dot(T(x,y),T(s,t))==a*(x*s+y*t))
        ck('half_intertwiner',T(*J(x,y))==J(*T(x,y)))
        ck('half_inverse',inv(*T(x,y))==(x,y) and T(*inv(s,t))==(s,t))
print('R168 exact rational model PASS',sum(C.values()),'assertions',dict(C))
print('All positive integer conformal triples:',sorted(classified))
print('Rational polar factors in [1,10]^3:',len(rational_polar))
