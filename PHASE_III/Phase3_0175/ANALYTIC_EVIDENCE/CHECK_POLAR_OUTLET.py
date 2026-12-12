"""Exact rational algebra checks, not a full Omega evaluator or a Lean build."""
from fractions import Fraction as F
from random import Random
import math

def b(m,n):
    if m<0 or n<0 or (m+n)%2==0: return F(0)
    return F(1,m-n)+F((-1)**n,m+n+2)
checks=0
for m in range(64):
    for n in range(64):
        assert b(m,n)==-b(n,m)
        assert b(m-1,n)-b(m+1,n)==b(m,n+1)-b(m,n-1)
        checks+=2
print('PASS exact kernel skew and commutation recurrence:',checks)
checks=0
for n in range(24):
    for m in range(n+2,n+100):
        assert b(m,n)**2<=F(4,(m-n)**2)
        if n%2: assert b(m,n)**2<=F(4*(n+1)**2,(m-n)**4)
        checks+=1
print('PASS pointwise rational tail majorants:',checks)
prev=(F(0),F(1))
for L in (1,2,4,8,16,32,64,128):
    r=sum(F(L*L,L*L+j*j) for j in range(1,L+1))/L
    lo,hi=F(1,2)/(r+F(1,2*L)),F(1,2)/r
    assert prev[0]<=lo<=hi<=prev[1] and hi-lo<=F(1,L)
    prev=lo,hi
print('PASS nested rational normalization brackets: 8')
# Direct sparse coordinate model: eta,h, then four independent lane modes at each age.
# Coordinates are unnormalized on eta and h, actual norms 5/4 and 15/64.
eta,h='eta','h';weights={eta:F(5,4),h:F(15,64)}
coef=[F(3,8),F(2,8),F(1,8),F(1,8)]
assert sum(c*c for c in coef)==weights[h]
def add(*xs):
    z={}
    for x in xs:
        for k,v in x.items():z[k]=z.get(k,F(0))+v
    return {k:v for k,v in z.items() if v}
def scale(a,x):return {k:a*v for k,v in x.items() if a*v}
def dot(x,y):return sum(weights.get(k,F(1))*v*y.get(k,0) for k,v in x.items())
def packet(j):return {(l,j):c for l,c in enumerate(coef)} # j<0 inlet, j>=0 outlet
w=packet(-1);d=add({h:F(1)},scale(-1,w))
def V(x):return add(x,scale(-F(64,15)*dot(d,x),d))
def U(x):
    a=x.get(eta,F(0));b=x.get(h,F(0))
    return add({k:v for k,v in x.items() if k not in weights},{eta:-a/2+F(3,8)*b,h:-2*a-b/2})
def S(x):return {(k if k in weights else (k[0],k[1]+1)):v for k,v in x.items()}
def T(x):return S(V(U(x)))
assert V({h:F(1)})==w and V(w)=={h:F(1)}
assert T({eta:F(1)})==add({eta:-F(1,2)},scale(-2,packet(0)))
assert T({h:F(1)})==add({eta:F(3,8)},scale(-F(1,2),packet(0)))
assert T(w)=={h:F(1)}
x={eta:F(1)}
for t in range(1,65):
    x=T(x)
    assert x==add({eta:(-F(1,2))**t},*(scale(-2*(-F(1,2))**k,packet(t-1-k)) for k in range(t)))
    assert dot(x,x)==F(5,4)
    assert sum(v*v for k,v in x.items() if k not in weights and k[1]>=0)==F(5,4)*(1-F(1,4)**t)
print('PASS actual-weight sparse comparison trajectory and capture: 64 rounds')
rng=Random(175)
for _ in range(200):
    x={k:F(rng.randrange(-7,8),8) for k in [eta,h]+[(l,j) for l in range(4) for j in range(-4,5)]}
    y=T(x)
    assert dot(y,y)==dot(x,x)
    assert V(V(x))==add(x)
print('PASS matched exchange involution and full step energy: 200 exact comparison states')
x=U({eta:F(1)});y=U(x)
for t in range(1,25):
    x=T(x);y=T(y)
    assert x.get(eta,0)**2==y.get(eta,0)**2/4
print('PASS phase-sensitive contrast before decay: 24 rounds')
print('Analytic binary label-prefix leakage:',math.sqrt(1-64/(9*math.pi**2)))
