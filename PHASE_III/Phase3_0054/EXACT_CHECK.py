from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(354); checks=0

def ck(cond):
    global checks
    assert cond
    checks+=1

# Reversed-word encoding, from the primitive constructors, not a graph distance oracle.
def step(v,c):
    z,d,w=v
    if d is None:
        return (z+1,None,()) if c==0 else (z,c,())
    return (z,d,(c,)+w)
def parent(v):
    z,d,w=v
    if d is None:return (z-1,None,())
    if not w:return (z,None,())
    return (z,d,w[1:])
def incoming(v):
    z,d,w=v
    return 0 if d is None else (w[0] if w else d)
def height(v):
    z,d,w=v
    return z if d is None else z+1+len(w)
def descend(v,w):
    for c in reversed(w):v=step(v,c)
    return v
def relative(r,v):
    w=[]
    for _ in range(abs(height(v)-height(r))):
        w.append(incoming(v));v=parent(v)
    return tuple(w)
def cone(r,v):
    z,d,w=r;zz,dd,ww=v
    if d is None:return z<=zz
    return dd==d and z==zz and len(ww)>=len(w) and (not w or ww[-len(w):]==w)
def randnode():
    z=rng.randrange(-7,8)
    if rng.randrange(3)==0:return (z,None,())
    return (z,rng.randrange(1,8),tuple(rng.randrange(8) for _ in range(rng.randrange(6))))
for _ in range(3000):
    r=randnode();w=tuple(rng.randrange(8) for _ in range(rng.randrange(10)));v=descend(r,w)
    ck(relative(r,v)==w);ck(cone(r,v));ck(height(v)-height(r)==len(w))
    v=randnode();ck(cone(r,v)==(descend(r,relative(r,v))==v))
    c=rng.randrange(8);ck(parent(step(v,c))==v);ck(incoming(step(v,c))==c)

# Data-valued budget; arbitrary exterior nodes use a harmless overestimate.
for _ in range(1200):
    r=randnode();p=rng.randrange(2,9);C=Q(rng.randrange(1,8),rng.randrange(1,8));F=[]
    for j in range(rng.randrange(12)):
        v=descend(r,tuple(rng.randrange(6) for _ in range(rng.randrange(5)))) if rng.randrange(2) else randnode()
        F.append((v,rng.randrange(6)))
    ws=[relative(r,v) for v,c in F];N=max((sum(a+1 for a in (c,)+w) for (v,c),w in zip(F,ws)),default=0)
    K=sum((Q(len(w)+1)/C)**2 for w in ws)
    n=N+rng.randrange(5);q=p+n;d=C*C*(Q(1,q-1)-Q(1,q))
    g=[C*(Q(1,q+1)**(len(w)+1)-Q(1,q)**(len(w)+1)) if cone(r,v) else Q(0) for (v,c),w in zip(F,ws)]
    ck(sum(a*a/d for a in g)<=K*d)
    f=[Q(rng.randrange(-9,10),rng.randrange(1,10)) for _ in F];M=sum(a*a for a in f)
    ck(sum(a*b for a,b in zip(f,g))**2/d<=M*K*d)
    for (v,c),w in zip(F,ws):
        if cone(r,v):ck(all(a<q for a in (c,)+w))

# Bessel/tail inequality on a rational orthonormal system (coordinate basis).
for _ in range(1000):
    dim=24;X=[Q(rng.randrange(-9,10),rng.randrange(1,10)) for _ in range(dim)]
    Y=[v if rng.randrange(3) else Q(0) for v in X];Z=[a-b for a,b in zip(X,Y)]
    n=rng.randrange(dim+1);m=rng.randrange(n,dim+1)
    tail=lambda a:sum(v*v for v in a[n:m])
    ck(tail(X)<=2*tail(Y)+2*tail(Z));ck(tail(Z)<=sum(v*v for v in Z))
    ck(sum(v*v for v in X)==sum(v*v for v in Y)+sum(v*v for v in Z))
    ck(tail(X)<=2*tail(Y)+2*sum(v*v for v in Z))
for k in range(40):
    eps=Q(1,2**k);small=Q(1,2**(k+2));ck(2*small+2*small==eps);ck(Q(1,2**(2*(k+2)+1))<=small)

# Explicit nonorthonormal counterexample to the mutation M6, exact rational ambient action.
dot=lambda x,y:sum(a*b for a,b in zip(x,y))
add=lambda x,y:tuple(a+b for a,b in zip(x,y))
scale=lambda a,x:tuple(a*b for b in x)
X=(Q(3,5),Q(0),Q(4,5));A=(Q(5,3),Q(0),Q(0));B=(Q(0),Q(1),Q(0))
a=dot(X,A);b=dot(X,B);T=add(X,add(scale(-2*a,A),scale(-2*b,B)));PT=scale(dot(X,T),X)
ck(dot(X,X)==1);ck(dot(A,A)!=1);ck(dot(A,B)==0);ck(PT==scale(-1,X));ck(dot(PT,PT)==dot(X,X));ck(T!=X);ck(dot(T,T)>dot(X,X))

# The exact global coefficient-tail transfer is an inequality, not a convergence test.
for p in range(2,15):
    for n in range(15):
        for m in range(n,n+12):
            v=sum((Q(q-1,4*q*(q+1)**2) for q in range(p+n,p+m)),Q(0))
            ck(v<=Q(1,4*(p+n)))
print('PASS',checks,'exact model assertions; no Lean execution')
