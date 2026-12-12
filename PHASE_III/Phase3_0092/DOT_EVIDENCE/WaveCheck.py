from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random

checks = dict.fromkeys(('Hamilton/symplectic','Lagrange','wave difference','cylinder cut','depth scaling'),0)

def eq(a,b,k):
    assert a==b,(k,a,b)
    checks[k]+=1

def prefix(u,v):
    n=0
    for a,b in zip(u,v):
        if a!=b: break
        n+=1
    return n

def refine(F,v,q):
    return sorted([u for u in F if u!=v]+[v+(i,) for i in range(q)])

def plus(a,b): return [x+y for x,y in zip(a,b)]
def scale(k,a): return [k*x for x in a]
def minus(a,b): return plus(a,scale(-1,b))

def matrix(q,F):
    mu=[Q(1,q**len(u)) for u in F]
    A=[[Q(0) if u==v else -mu[j]*Q(q-1,q+1)*(q**(1+2*prefix(u,v))+1)
         for j,v in enumerate(F)] for u in F]
    for i,row in enumerate(A): row[i]=-sum(row)
    return mu,A

def apply(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]

def solve(A,y):
    K=[row[:]+[y[i]] for i,row in enumerate(A)]
    n=len(K)
    for i in range(n):
        p=next(j for j in range(i,n) if K[j][i])
        K[p],K[i]=K[i],K[p]
        K[i]=scale(1/K[i][i],K[i])
        for j in range(n):
            if j!=i: K[j]=minus(K[j],scale(K[j][i],K[i]))
    return [row[-1] for row in K]

def resolvent(A,k,x):
    return solve([[int(i==j)+k*k*v for j,v in enumerate(row)] for i,row in enumerate(A)],x)

def step(A,k,x,p):
    m=resolvent(A,k,plus(x,scale(k,p)))
    return minus(scale(2,m),x),minus(p,scale(2*k,apply(A,m)))

def pairing(mu,u,v): return sum(m*x*y for m,x,y in zip(mu,u,v))
def energy(mu,A,x,p): return pairing(mu,p,p)+pairing(mu,x,apply(A,x))
def omega(mu,x,p,y,r): return pairing(mu,x,r)-pairing(mu,y,p)

def lag(mu,A,h,x,y):
    return pairing(mu,minus(y,x),minus(y,x))/(2*h)-h*pairing(mu,plus(x,y),apply(A,plus(x,y)))/8

def coarsen(mu,F,G,x):
    return [sum(m*z for m,w,z in zip(mu,F,x) if w[:len(v)]==v)*q**len(v) for v in G]

rng=Random(1706)
for q,run in product(range(2,7),range(12)):
    leaves=[()]
    for _ in range(1+run%4):
        leaves=refine(leaves,rng.choice(leaves),q)
    fine=refine(leaves,rng.choice(leaves),q)
    mu,A=matrix(q,fine)
    _,B=matrix(q,leaves)
    m=len(fine)
    data=lambda:[Q(rng.randrange(-5,6),rng.randrange(1,8)) for _ in range(m)]
    x,p,y,r=data(),data(),data(),data()
    for k in (Q(1,17),Q(1,2),Q(2)):
        h=2*k
        X,P=step(A,k,x,p)
        Y,R=step(A,k,y,r)
        eq(step(A,-k,X,P),(x,p),'Hamilton/symplectic')
        eq(energy(mu,A,X,P),energy(mu,A,x,p),'Hamilton/symplectic')
        eq(omega(mu,X,P,Y,R),omega(mu,x,p,y,r),'Hamilton/symplectic')
        eq(minus(X,x),scale(k,plus(P,p)),'Hamilton/symplectic')
        eq(minus(P,p),scale(-k,apply(A,plus(X,x))),'Hamilton/symplectic')
        D1=(lag(mu,A,h,plus(x,y),X)-lag(mu,A,h,minus(x,y),X))/2
        D2=(lag(mu,A,h,x,plus(X,y))-lag(mu,A,h,x,minus(X,y)))/2
        eq(D1,-pairing(mu,p,y),'Lagrange')
        eq(D2,pairing(mu,P,y),'Lagrange')
        Xb,_=step(A,-k,x,p)
        eq(minus(plus(X,Xb),scale(2,x)),scale(-h*h,apply(A,resolvent(A,k,x))),'wave difference')
        eq(step(B,k,coarsen(mu,fine,leaves,x),coarsen(mu,fine,leaves,p)),
           (coarsen(mu,fine,leaves,X),coarsen(mu,fine,leaves,P)),'cylinder cut')

def scalar_step(lam,h):
    s=h*h*lam/4
    return ((1-s)/(1+s), h/(1+s), -lam*h/(1+s))

for q,n,h in product(range(2,31),range(8),(Q(1,7),Q(2,3),Q(2))):
    lam=Q((q-1)*q**n)
    a,b,c=scalar_step(lam,h)
    eq(a*a-b*c,1,'depth scaling')
    A,B,C=scalar_step(q*q*lam,h/q)
    eq((A,B,C),(a,b/q,q*c),'depth scaling')
    d=isqrt(q)
    if d*d==q:
        A,B,C=scalar_step(q*lam,h/d)
        eq((A,B,C),(a,b/d,d*c),'depth scaling')

print(f'{sum(checks.values())} exact rational checks: {checks}')
