from fractions import Fraction as F
from itertools import product
from random import Random
from functools import lru_cache

# Independent regular selected-tree and finite coefficient models.
# The finite-cut calculation below is a primitive gradient sum, not a Lean kernel run.
checks=0
def check(h):
    global checks
    assert h
    checks+=1
@lru_cache(None)
def words(q,n):
    return tuple(product(range(q),repeat=n))

def coeff(q,H,v):
    mean={H:v}
    for d in range(H-1,-1,-1):
        mean[d]={w:sum((mean[d+1][w+(c,)] for c in range(q)),F(0))/q for w in words(q,d)}
    p={():mean[0][()]}
    for d in range(1,H+1):
        p.update({w:mean[d][w]-mean[d-1][w[:-1]] for w in words(q,d)})
    return p

def rate(q,w): return 0 if not w else (q-1)*q**(len(w)-1)
def B(q,p,r): return sum((F(1,q**len(w))*p[w]*r[w] for w in p),F(0))
def energy(q,p,r): return sum((F(rate(q,w),q**len(w))*p[w]*r[w] for w in p),F(0))
def Op(q,p): return {w:rate(q,w)*a for w,a in p.items()}
def R(q,p): return {w:a/F(1+rate(q,w)) for w,a in p.items()}
def S(q,p): return {w:rate(q,w)*a/F(1+rate(q,w)) for w,a in p.items()}
def add(p,r): return {w:a+r[w] for w,a in p.items()}
def lift(q,p,w,H=None):
    val=p[()]
    for d in range(1,len(w)+1):
        v=w[:d]
        if v not in p:continue
        decay=1-F(1,q**(len(w)-d+1))
        if H is not None:decay/=1-F(1,q**(H-d+1))
        val+=p[v]*decay
    return val

def cut(q,p,r,H,fixed=False):
    P={w:lift(q,p,w,H if fixed else None) for d in range(H+1) for w in words(q,d)}
    Q={w:lift(q,r,w,H if fixed else None) for d in range(H+1) for w in words(q,d)}
    return sum(((P[w]-P[w[:-1]])*(Q[w]-Q[w[:-1]]) for d in range(1,H+1) for w in words(q,d)),F(0))

def cutoff_formula(q,p,r,H,fixed=False):
    total=F(0)
    for w in p:
        if not w:continue
        f=1-F(1,q**(H-len(w)+1))
        total+=F(q-1,q)*p[w]*r[w]*(1/f if fixed else f)
    return total

rng=Random(137)
for q in (2,3,4):
    for d in range(4):
        for trial in range(3):
            p=coeff(q,d,{w:F(rng.randint(-8,8),rng.randint(1,6)) for w in words(q,d)})
            r=coeff(q,d,{w:F(rng.randint(-8,8),rng.randint(1,6)) for w in words(q,d)})
            rp,sp=R(q,p),S(q,p)
            dp=Op(q,p)
            check(Op(q,rp)==sp)
            check(add(rp,sp)==p)
            check(R(q,add(p,dp))==p)
            check(B(q,rp,r)==B(q,p,R(q,r)))
            check(B(q,rp,rp)<=B(q,p,p))
            check(B(q,sp,sp)<=B(q,p,p))
            check(B(q,dp,r)==energy(q,p,r))
            check(energy(q,p,p)>=0)
            check(B(q,p,p)+energy(q,p,p)<=2*(B(q,p,p)+B(q,dp,dp)))
            for n in range(d):
                for u in words(q,n):
                    for val in (p,r,rp,sp,dp):
                        check(sum(val[u+(c,)] for c in range(q))==0)
            for H in range(max(1,d),max(1,d)+3):
                e=cut(q,p,r,H)
                check(e==cutoff_formula(q,p,r,H))
                check(cut(q,p,p,H)<=energy(q,p,p))
                check(cut(q,p,r,H,True)==cutoff_formula(q,p,r,H,True))
                check(cut(q,p,p,H,True)>=energy(q,p,p))
                check((cut(q,add(p,r),add(p,r),H)-cut(q,p,p,H)-cut(q,r,r,H))/2==e)
# A proper-domain example: two opposite child coefficients at distinct even-depth roots,
# of size q^-n at depth 2n. Base and form weights have geometric sums, operator weight is constant.
for q in range(2,9):
    for H in range(1,21):
        base=sum((2*F(1,q**(2*n+1))*F(1,q**(2*n)) for n in range(H)),F(0))
        form=sum((2*F(q-1,q)*F(1,q**(2*n)) for n in range(H)),F(0))
        op=sum((2*F((q-1)**2,q)*q**(2*n)*F(1,q**(2*n)) for n in range(H)),F(0))
        check(base==2*F(1,q)*(1-F(1,q**(4*H)))/(1-F(1,q**4)))
        check(form==2*F(q-1,q)*(1-F(1,q**(2*H)))/(1-F(1,q**2)))
        check(op==2*F((q-1)**2,q)*H)
print(f'PASS R137 exact regular-tree and coefficient models: {checks} assertions; sampled cuts distinguished from fixed-leaf solves.')
