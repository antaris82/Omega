"""Finite rational reference model. Not a kernel proof, no physical dynamics."""
from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(329); checks=0

def check(p):
    global checks
    assert p
    checks+=1

def energy(x): return sum(t*t for t in x)
def diff(x,y): return [a-b for a,b in zip(x,y)]
def circ(s): return -2*s/(1+s*s),(1-s*s)/(1+s*s)
def debt(sig,tau):
    p=[False]
    for a,b in zip(sig,tau):p.append(p[-1]^(a!=b))
    return p

def G(x,m,a,d):
    y=x[:]
    for n,on in enumerate(m):
        if on:
            i,j=2*n+1,2*n+2
            y[i],y[j]=a*x[i]-d*x[j],d*x[i]+a*x[j]
    return y

def J(x,sig):
    y=[]
    for k,s in enumerate(sig):
        z=1 if s else -1
        y.extend([-z*x[2*k+1],z*x[2*k]])
    return y

def T(x,m,sig,a,d): return G(J(G(x,m,a,-d),sig),m,a,d)

# Finite end truncation includes one spare pair to carry parity debt.
# Never assert target on the spare pair when the number of discrepancies is odd.
for l in range(1,6):
    for sig in product((False,True),repeat=l):
        for tau in product((False,True),repeat=l):
            p=debt(sig,tau); m=p[1:]; s=(*sig,True)
            x=[F(i+1,2*i+1) for i in range(2*(l+1))]
            check(T(x,m,s,F(1),F(0))==J(x,s))
            target=(*tau,not p[-1])
            check(T(x,m,s,F(-1),F(0))==J(x,target))
            check(all((p[k]^p[k+1])==(sig[k]!=tau[k]) for k in range(l)))
            for k in range(l):check(2*k+2<2*(k+1)+1)

for l in (1,2,3,7,16,32):
    for _ in range(120):
        x=[F(rng.randint(-9,9),rng.randint(1,13)) for i in range(2*(l+1))]
        y=[F(rng.randint(-9,9),rng.randint(1,13)) for i in x]
        s=tuple(bool(rng.getrandbits(1)) for _ in range(l+1))
        m=tuple(bool(rng.getrandbits(1)) for _ in range(l))
        u,v=F(rng.randint(-20,20),20),F(rng.randint(-20,20),20)
        a,d=circ(u); b,e=circ(v); g=G(x,m,a,d)
        chi=(a-b)**2+(d-e)**2
        check(a*a+d*d==1);check(chi==4*(u-v)**2/((1+u*u)*(1+v*v)))
        check(chi<=4*(u-v)**2);check(G(g,m,a,-d)==x);check(energy(g)==energy(x))
        for n in range(l+1):
            check(energy(g[:2*n+1])==energy(x[:2*n+1]))
            check(energy(g[:2*n])<=energy(x[:2*n+2]))
        for n in range(l+1):
            r=rng.randint(n+1,l+1)
            # r=l+1 includes the spare pair, cap comparison at full support
            check(energy(g[2*(n+1):2*r])<=energy(x[2*n:2*(r+1)]))
        mass=sum(x[2*k+1]**2+x[2*k+2]**2 for k,on in enumerate(m) if on)
        check(energy(diff(g,G(x,m,b,e)))==chi*mass)
        z=T(x,m,s,a,d); w=T(y,m,s,a,d)
        check(energy(z)==energy(x));check(T(z,m,s,a,d)==[-i for i in x])
        check(sum(i*j for i,j in zip(z,y))==-sum(i*j for i,j in zip(x,w)))
        check(energy(diff(z,T(x,m,s,b,e)))<=4*chi*energy(x))
        check(energy(diff(z,T(x,m,s,b,e)))<=16*(u-v)**2*energy(x))
# Counterexample: cutting a rotated cross plane at an even prefix loses equality.
x=[F(0),F(1),F(0),F(0)];g=G(x,[True],F(0),F(1));check(energy(g[:2])!=energy(x[:2]))
# Off-circle active rotation fails energy; empty mask is an exception.
check(energy(G(x,[True],F(0),F(0)))!=energy(x));check(G(x,[False],F(0),F(0))==x)
print(f'PASS {checks} exact rational finite-model assertions (not a kernel proof)')
