from fractions import Fraction as F
from itertools import product
import random
count=0
def check(x):
    global count
    assert x
    count+=1

def debt(s,t):
    p=[0]
    for x,y in zip(s,t):p.append(p[-1]^(x!=y))
    return p

def G(x,p,a,d):
    y=x[:]
    for n,on in enumerate(p[1:]):
        i=2*n+1;j=i+1
        if on and j<len(x):y[i],y[j]=a*x[i]-d*x[j],d*x[i]+a*x[j]
    return y

def J(x,s):
    return [v for i,b in enumerate(s) for v in (-b*x[2*i+1],b*x[2*i])]

def T(x,s,p,a,d):return G(J(G(x,p,a,-d),s),p,a,d)
def e(n,k):return [F(i==k) for i in range(n)]
def norm(x):return sum(v*v for v in x)
params=[F(-3),F(-2),F(-1),F(-2,3),F(-1,4),F(0),F(2,5),F(1),F(5,3),F(3)]
rng=random.Random(331)
patterns=list(product([-1,1],repeat=3))
pairs=list(product(patterns,repeat=2))+[(tuple(rng.choice([-1,1]) for _ in range(10)),tuple(rng.choice([-1,1]) for _ in range(10))) for _ in range(120)]
for s,t in pairs:
    # Padding ensures the first crossing and both adjacent pair blocks are represented.
    # No claim about the infinite endpoint is inferred from truncated boundary data.
    first=next((i for i,(x,y) in enumerate(zip(s,t)) if x!=y),None)
    s=s+(1,)*3;t=t+(1,)*3;p=debt(s,t);N=2*len(s)
    for z in params:
        a=-2*z/(1+z*z);d=(1-z*z)/(1+z*z)
        check(a*a+d*d==1);check((d==0)==(z in (-1,1)))
        check((d>0)==(z*z<1))
        if first is not None:
            j=first;check(p[j]==0 and p[j+1]==1)
            X=T(e(N,2*j),s,p,a,d)
            check(X[2*j+2]==d*s[j]);check(X[2*j+2]**2==d*d)
            check(J(e(N,2*j),s)[2*j+2]==0)
            check(X[2*j+1]==a*s[j]);check(norm(X)==1)
            check((X[2*j+2]**2==0)==(d==0))
        else:
            for k in range(N):check(T(e(N,k),s,p,a,d)==J(e(N,k),s))
        # For d=0 test endpoint on all complete interior planes, not the last boundary block.
        if d==0:
            for k in range(N-2):check(T(e(N,k),s,p,a,d)==J(e(N,k),s if a==1 else t))
# Chains: finite exact single-coordinate witness, threshold is squared distance.
for chain in product([-1,1],repeat=9):
    gaps=[(x-y)**2 for x,y in zip(chain,chain[1:])]
    check(all(g in (0,4) for g in gaps))
    if chain[0]!=chain[-1]:check(4 in gaps)
    if all(g<=1 for g in gaps):check(chain[0]==chain[-1])
# Bracket invariant only: discontinuous step functions illustrate the constructed
# Cauchy bracket, not a numerical proof of a universal topological theorem.
for q in (F(-4,5),F(-1,3),F(0),F(3,7),F(9,10)):
    l,r=F(-1),F(1)
    for n in range(40):
        check(l<q<=r);check(r-l==F(2,2**n))
        m=(l+r)/2
        if m<q:l=m
        else:r=m
print(f'PASS {count} exact rational finite-model assertions; not a kernel check')
