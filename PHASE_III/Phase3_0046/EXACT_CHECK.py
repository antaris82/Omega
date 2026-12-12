from fractions import Fraction as F
from itertools import product
import random
rng=random.Random(3046)
n=0
def ck(v):
    global n
    assert v,n
    n+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mul(a,x):return tuple(a*b for b in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def j(x,s):return tuple(v for k,h in enumerate(s) for v in (-h*x[2*k+1],h*x[2*k]))
def flip(x,s):return tuple(v for k,h in enumerate(s) for v in (x[2*k],h*x[2*k+1]))
def dsq(x,y,s):return dot(y,y)-(dot(x,y)**2+dot(j(x,s),y)**2)/dot(x,x)
for dim in (4,6,8):
    sig0=(1,)*(dim//2)
    for _ in range(1200):
        x,y,z=[tuple(F(rng.randint(-6,6),rng.randint(1,7)) for _ in range(dim)) for _ in range(3)]
        if dot(x,x)==0:continue
        sig=tuple(rng.choice((-1,1)) for _ in sig0)
        # Represent a unit anchor as x/sqrt(E(x)); its quadratic contractions are exact.
        ex=dot(x,x); p=j(x,sig0);q=j(x,sig)
        g=lambda v,w:(dot(p,v)*dot(p,w)-dot(q,v)*dot(q,w))/ex
        ck(dsq(x,y,sig)-dsq(x,y,sig0)==g(y,y))
        ck(g(y,z)==g(z,y))
        ck(g(y,add(y,z))==g(y,y)+g(y,z))
        ck(dsq(flip(x,sig),flip(y,sig),sig)==dsq(x,y,sig0))
        xf,yf,zf=flip(x,sig),flip(y,sig),flip(z,sig)
        ck((dot(j(xf,sig0),yf)*dot(j(xf,sig0),zf)-dot(j(xf,sig),yf)*dot(j(xf,sig),zf))/ex==-g(y,z))
        # Real tangent: orthogonalize raw y to x; unnormalized x stands for A=x/sqrt(ex).
        # Use the coordinate X=y_perp/sqrt(ex), avoiding irrational roots.
        v=add(y,mul(-dot(x,y)/ex,x)); ev=dot(v,v)/ex
        for t in (F(0),F(1,3),F(-2,5)):
            h=add(x,mul(t,v)); eh=dot(h,h)
            ck(eh==ex*(1+t*t*ev))
            c=dot(p,v)/ex; d=dot(q,v)/ex
            lhs=dsq(x,h,sig0)/eh
            rhs=t*t*(ev-c*c)/(1+t*t*ev)
            ck(lhs==rhs)
            ck(0<= t*t*(ev-c*c)-lhs <= t**4*ev**2)
            ck((dsq(x,h,sig)-dsq(x,h,sig0))/eh==t*t*(c*c-d*d)/(1+t*t*ev))
# Balanced anchor e0+e2, p and q share common factor 1/sqrt(2).
x=(F(1),F(0),F(1),F(0));p=j(x,(1,1));q=j(x,(1,-1));ex=dot(x,x)
ck(dot(p,q)==0 and dot(p,p)==dot(q,q)==ex)
for r,s,t,v in product(map(F,range(-3,4)),repeat=4):
    y=add(mul(r,p),mul(s,q));z=add(mul(t,p),mul(v,q))
    # Normalized basis vectors P=p/sqrt(ex), Q=q/sqrt(ex)
    ck((dot(p,y)*dot(p,z)-dot(q,y)*dot(q,z))/ex**2==r*t-s*v)
    for lam in (F(1,3),F(1),F(2),F(5,3)):
        a=(lam+1/lam)/2; d=(lam-1/lam)/2
        ck(a*a-d*d==1)
        ck((a*r+d*s)*(a*t+d*v)-(d*r+a*s)*(d*t+a*v)==r*t-s*v)
        ck(a*(a*r+d*s)-d*(d*r+a*s)==r)
        ck(-d*(a*r+d*s)+a*(d*r+a*s)==s)
ck(F(5,4)**2+F(3,4)**2!=1) # boost is not an E-isometry
ck(dsq(x,p,(1,1))==0 and dsq(x,p,(1,-1))==ex)
ck(dsq(x,q,(1,-1))==0 and dsq(x,q,(1,1))==ex)
print(f'PASS {n} exact rational finite-model assertions; not a kernel proof')
