from fractions import Fraction as F
from random import Random
from collections import Counter
rng=Random(580057)
c=Counter()
def ck(k,x):
    assert x,k
    c[k]+=1
# finitely supported sequences on {v,w0,w1,...}, not a finite-dimensional endomorphism

def clean(x): return {i:a for i,a in x.items() if a}
def add(x,y): return clean({i:x.get(i,0)+y.get(i,0) for i in x.keys()|y.keys()})
def scale(a,x): return clean({i:a*b for i,b in x.items()})
def dot(x,y): return sum((a*y.get(i,0) for i,a in x.items()),F(0))
def sh(x): return {i+2 if i>=1 else 0:a for i,a in x.items()}
def back(x): return {i-2 if i>=3 else 0:a for i,a in x.items() if i==0 or i>=3}
def proj(x): return {i:a for i,a in x.items() if i!=0}
def rot(a,b,x):
    u,v=x.get(1,0),x.get(0,0)
    return clean({**x,1:a*u-b*v,0:b*u+a*v})
w={1:F(1)};v={0:F(1)};a,b=F(3,5),F(4,5)
T=lambda x:rot(a,b,sh(rot(0,1,x)))
S=lambda x:rot(0,-1,back(rot(a,-b,x)))
B=rot(a,b,w)
S1=lambda x:add(S(x),scale(dot(B,x),w))
for j in range(500):
    x=clean({i:F(rng.randrange(-8,9),rng.randrange(1,9)) for i in range(1+rng.randrange(24))})
    y=clean({i:F(rng.randrange(-8,9),rng.randrange(1,9)) for i in range(1+rng.randrange(24))})
    ck('shift_isometric',dot(sh(x),sh(y))==dot(x,y))
    ck('shift_left_inverse',back(sh(x))==x)
    ck('shift_omits_w',dot(w,sh(x))==0)
    ck('rotated_isometric',dot(T(x),T(y))==dot(x,y))
    ck('rotated_left_inverse',S(T(x))==x)
    ck('perturbed_left_inverse',S1(T(x))==x)
    ck('orthogonality_range',dot(B,T(x))==0)
    ck('additivity_shift',sh(add(x,y))==add(sh(x),sh(y)))
    z=proj(x); m=rng.randrange(18); n=m+rng.randrange(18)
    partial=lambda z,k:sum((z.get(i,0)**2 for i in range(1,2*k+1)),F(0))
    ck('forward_prefix',partial(sh(z),n+1)==partial(z,n))
    ck('back_prefix',partial(back(z),n)+partial(z,1)==partial(z,n+1))
    ck('forward_tail',partial(sh(z),n+1)-partial(sh(z),m+1)==partial(z,n)-partial(z,m))
    ck('back_tail',partial(back(z),n)-partial(back(z),m)==partial(z,n+1)-partial(z,m+1))
    keys=list(range(1+rng.randrange(20))); weights={i:F(rng.randrange(20),rng.randrange(1,10)) for i in keys}; thresholds={i:rng.randrange(20) for i in keys}; seq=[rng.choice(keys) for _ in range(rng.randrange(40))]; dedup=list(dict.fromkeys(reversed(seq)))
    ck('dedup_sum',sum(weights[i] for i in dedup)<=sum(weights[i] for i in seq))
    ck('dedup_max',max((thresholds[i] for i in dedup),default=0)<=max((thresholds[i] for i in seq),default=0))
    ck('dedup_membership',set(dedup)==set(seq))
    X={i:F(rng.randrange(-4,5),rng.randrange(1,7)) for i in dedup}; U={i:F(rng.randrange(-4,5),rng.randrange(1,7)) for i in keys}; M=dot(X,X); K=sum((U[i]**2 for i in seq),F(0)); ck('repeated_budget_bound',dot(X,U)**2<=M*K)
pt=proj(T(w)); A=dot(w,proj(S(pt))); A1=dot(w,proj(S1(pt))); rhs=dot(pt,pt)
ck('explicit_range_defect',dot(B,pt)==-F(12,25)); ck('explicit_difference',A1-A==-F(12,25)); ck('pair_counterexample',A==rhs==F(16,25) and A1==F(4,25)); ck('not_surjective',dot(B,B)==1)
# An abstract obstruction to using only the two tail estimates at k=0, not N6 on Omega.
ck('N6_scalar_bound_insufficient',F(7,10)**2<=F(1,2) and F(7,20)**2<=F(1,8) and (F(7,10)+F(7,20))**2>1)
for k,n in sorted(c.items()): print(k,n)
print('PASS',sum(c.values()),'exact rational model assertions; no Lean/kernel or actual Omega execution')
