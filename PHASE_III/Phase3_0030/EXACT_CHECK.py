"""Exact rational finitely supported reference model. Not a Lean or infinite-carrier proof."""
from fractions import Fraction as Q
import random
rng=random.Random(330)
count=0

def ck(cond):
    global count
    assert cond
    count+=1

def clean(x):return {i:Q(v) for i,v in x.items() if v}
def add(x,y):return clean({i:x.get(i,0)+y.get(i,0) for i in x.keys()|y.keys()})
def scale(a,x):return clean({i:a*v for i,v in x.items()})
def sub(x,y):return add(x,scale(-1,y))
def pair(x,y):return sum((v*y.get(i,0) for i,v in x.items()),Q(0))
def en(x):return pair(x,x)
def delta(x,y):return en(sub(x,y))
def mask_index(m,i):return i!=0 and m((i-1)//2)
def mask(m,x):return clean({i:v for i,v in x.items() if mask_index(m,i)})
def rot(m,a,d,x):
    out={0:x.get(0,0)}
    for n in range((max(x,default=0)+1)//2):
        i,j=2*n+1,2*n+2
        u,v=x.get(i,0),x.get(j,0)
        out[i],out[j]=(a*u-d*v,d*u+a*v) if m(n) else (u,v)
    return clean(out)
def quarter(m,x):return rot(m,Q(0),Q(1),x)
def realrot(m,a,d,x):
    z=mask(m,x)
    return add(sub(x,z),add(scale(a,z),scale(d,quarter(m,z))))
def J(s,x):
    out={}
    for i,v in x.items():
        n=i//2
        out[i^1]=(1 if s(n) else -1)*(1 if i%2==0 else -1)*v
    return clean(out)
def debt(s,t,n):return sum(s(i)!=t(i) for i in range(n))%2==1
def paritymask(s,t):return lambda n:debt(s,t,n+1)
def T(s,t,a,d,x):
    m=paritymask(s,t)
    return rot(m,a,d,J(s,rot(m,a,-d,x)))
def circle(s):return -2*s/(1+s*s),(1-s*s)/(1+s*s)
def chord(a,d,f,g):return (a-f)**2+(d-g)**2

def randomvec():return clean({i:Q(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(rng.randrange(1,29))})
def bits():
    z=[bool(rng.randrange(2)) for _ in range(25)];tail=bool(rng.randrange(2))
    return lambda n:z[n] if n<len(z) else tail

points=[Q(i,7) for i in range(-9,10)]+[Q(-1),Q(0),Q(1)]
for _ in range(240):
    s,t=bits(),bits(); m=paritymask(s,t); x,y=randomvec(),randomvec(); r=Q(rng.randrange(-7,8),5)
    a,d,f,g=[Q(rng.randrange(-8,9),rng.randrange(1,9)) for _ in range(4)]
    M=mask(m,x);K=quarter(m,M)
    ck(realrot(m,a,d,x)==rot(m,a,d,x))
    ck(rot(m,a,d,add(x,y))==add(rot(m,a,d,x),rot(m,a,d,y)))
    ck(rot(m,a,d,scale(r,x))==scale(r,rot(m,a,d,x)))
    ck(rot(m,a,d,rot(m,f,g,x))==rot(m,a*f-d*g,a*g+d*f,x))
    ck(rot(m,Q(1),Q(0),x)==x)
    ck(quarter(m,K)==scale(-1,M))
    ck(en(K)==en(M));ck(pair(M,K)==0)
    ck(delta(rot(m,a,d,x),rot(m,f,g,x))==chord(a,d,f,g)*en(M))
    ck(delta(rot(m,a,d,x),rot(m,f,g,x))<=chord(a,d,f,g)*en(x))
    ck(chord(a,-d,f,-g)==chord(a,d,f,g))
    ck(T(s,t,Q(1),Q(0),x)==J(s,x));ck(T(s,t,Q(-1),Q(0),x)==J(t,x))
    for u,v in [(rng.choice(points),rng.choice(points)) for _ in range(8)]:
        a,d=circle(u);f,g=circle(v)
        ck(a*a+d*d==1)
        ck(rot(m,a,-d,rot(m,a,d,x))==x)
        ck(rot(m,a,d,rot(m,a,-d,x))==x)
        ck(pair(rot(m,a,d,x),rot(m,a,d,y))==pair(x,y))
        ck(pair(rot(m,a,d,x),y)==pair(x,rot(m,a,-d,y)))
        X=T(s,t,a,d,x);Y=T(s,t,a,d,y);Z=T(s,t,f,g,x)
        ck(T(s,t,a,d,X)==scale(-1,x));ck(pair(X,Y)==pair(x,y));ck(pair(X,y)==-pair(x,Y))
        ck(delta(X,Z)<=4*chord(a,d,f,g)*en(x))
        ck(chord(a,d,f,g)==4*(u-v)**2/((1+u*u)*(1+v*v)))
        ck(delta(X,Z)<=16*(u-v)**2*en(x))
        ck(delta(rot(m,a,d,x),rot(m,a,d,y))==delta(x,y))
# First differing sign: every strictly interior parameter has a crossed coefficient.
for first in range(30):
    s=lambda n:True;t=lambda n:n!=first
    m=paritymask(s,t)
    ck(all(not m(i) for i in range(first)));ck(all(m(i) for i in range(first,first+40)))
    e={2*first:Q(1)}
    for u in [Q(i,11) for i in range(-10,11)]:
        a,d=circle(u);w=T(s,t,a,d,e)
        ck(d!=0);ck(w.get(2*first+2,0)==d)
        ck(T(s,t,a,d,w)==scale(-1,e))
# Explicit countermodel outside circle.
m=lambda n:True
ck(en(rot(m,Q(2),Q(0),{1:Q(1)}))==4)
print(f'PASS {count} exact rational finitely supported model assertions; no kernel or infinite-carrier claim')
