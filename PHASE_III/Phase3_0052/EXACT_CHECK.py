from fractions import Fraction as Q
from collections import Counter
from random import Random
counts=Counter()
def ck(k,h):
    assert h,k
    counts[k]+=1
# Rational transcription of the host-confirmed profile identities; not a Lean semantics test.
def scan(p,w):
    if not w:return True,0
    inside,k=scan(p,w[1:]);return (True,k+1) if inside and w[0]<p else (False,k)
def norm(p,k):return sum((Q(1,p)**(2*j) for j in range(k)),Q(0))
def inputp(p,w):return (1-Q(1,p)**scan(p,w)[1])/p
def pot(p,q,w):return inputp(p,w)+Q(p-1,p*(q-1))*Q(1,q)**len(w)
def edge(p,q,w,c,k):
    if c>=q or any(j>=q for j in w):return Q(0)
    return norm(p,k)*(pot(p,q,w)-pot(p,q,(c,)+w))
def lim(p,w,c,k):return norm(p,k)*(inputp(p,w)-inputp(p,(c,)+w))
rng=Random(352)
for p in range(2,9):
    for q in range(p,p+13):
        for k in range(1,8):
            C=norm(p,k)*Q(p-1,p)
            d=C*C*(Q(1,q-1)-Q(1,q))
            ck('increment_factor',d==norm(p,k)**2*Q((p-1)**2,p*p)*(Q(1,q-1)-Q(1,q)))
            for _ in range(10):
                w=tuple(rng.randrange(q) for _ in range(rng.randrange(8)));c=rng.randrange(q);h=len(w)+1
                e0=edge(p,q,w,c,k);e1=edge(p,q+1,w,c,k)
                ck('stable_profile',e0==lim(p,w,c,k)+C*Q(1,q)**h)
                ck('power_bound',0<=Q(1,q)**h-Q(1,q+1)**h<=h*(Q(1,q)-Q(1,q+1)))
                ck('unit_square_bound',(e1-e0)**2/d<=Q(h*h)/(C*C)*d)
    for _ in range(30):
        F=[(tuple(rng.randrange(10) for _ in range(rng.randrange(6))),rng.randrange(10),Q(rng.randrange(-7,8),rng.randrange(1,9))) for _ in range(rng.randrange(1,8))]
        k=rng.randrange(1,6);C=norm(p,k)*Q(p-1,p)
        N=max([p]+[max((c,)+w)+1 for w,c,x in F]);A=sum((abs(x)*(len(w)+1) for w,c,x in F),Q(0));S=Q(0)
        for q in range(N,N+16):
            d=C*C*(Q(1,q-1)-Q(1,q));raw=sum((x*(edge(p,q+1,w,c,k)-edge(p,q,w,c,k)) for w,c,x in F),Q(0));sq=raw*raw/d;S+=sq
            ck('finite_weight_domination',sq<=A*A/(C*C)*d)
            ck('finite_tail',S<=A*A/Q(N-1))
for p in range(2,20):
    S=Q(0)
    for q in range(p,p+40):
        S+=Q(q-1,4*q*(q+1)**2)
        ck('singleton_partial_fraction',S==(2*sum((Q(1,m*m) for m in range(p+1,q+2)),Q(0))-Q(1,p)+Q(1,q+1))/4)
        ck('singleton_bound',S<=Q(1,4*p))
# Generic finite-dimensional model only: marked plane W=xy, V=line (3/5,0,4/5).
x=(Q(3,5),Q(0),Q(4,5)); y=(Q(0),Q(3,5),Q(4,5))
dot=lambda a,b:sum((u*v for u,v in zip(a,b)),Q(0))
P=tuple(dot(x,y)*u for u in x);R=tuple(u-v for u,v in zip(y,P))
ck('rotation_residual',dot(y,y)==dot(P,P)+dot(R,R)==1 and dot(R,R)>0 and dot(x,R)==0)
for k,v in sorted(counts.items()):print(k,v,'PASS')
print('TOTAL',sum(counts.values()),'PASS')
