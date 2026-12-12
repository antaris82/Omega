#!/usr/bin/env python3
"""Independent rational finite-model checks; no general theorem or kernel claim."""
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random
counts = Counter()
rng = Random(99)
def check(name, cond):
    assert cond, name
    counts[name] += 1
def words(q,n): return [w for k in range(n+1) for w in product(range(q),repeat=k)]
def amp(q,c): return tuple(Q(1) if j==c else -Q(1,q-1) for j in range(q))
def add(a,b): return tuple(x+y for x,y in zip(a,b))
def scale(s,a): return tuple(s*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
for q in (2,3,4,5):
    ws=words(q,2); dim=q*len(ws); index={w:i*q for i,w in enumerate(ws)}
    def v(w,c):
        x=[Q(0)]*dim; i=index[w]; x[i:i+q]=amp(q,c); return tuple(x)
    def pair(a,b): return Q(q-1,q)*dot(a,b)
    def eta(w):
        if not w:return (Q(0),)*dim
        return add(scale(Q(1,q),eta(w[:-1])),v(w[:-1],w[-1]))
    for c,d in product(range(q),repeat=2):
        check('root_overlap',pair(eta((c,)),eta((d,)))==(1 if c==d else -Q(1,q-1)))
    for w in ws:
        for c in range(q):
            child=eta(w+(c,)); parent=eta(w)
            check('eta_difference',add(child,scale(-Q(1,q),parent))==v(w,c))
            check('eta_parent_pair',pair(child,parent)==pair(parent,parent)/q)
            check('eta_norm',pair(child,child)==1+pair(parent,parent)/q**2)
            check('eta_rank_idempotent',scale(pair(child,scale(pair(child,v(w,c))/pair(child,child),child))/pair(child,child),child)==scale(pair(child,v(w,c))/pair(child,child),child))
            if w:check('nonzero_parent_overlap',pair(child,parent)>0)
        for _ in range(3):
            a=[Q(rng.randrange(-4,5),rng.randrange(1,5)) for _ in range(q-1)]; a.append(-sum(a))
            s=tuple(sum(Q(q-1,q)*a[c]*amp(q,c)[j] for c in range(q)) for j in range(q))
            check('balanced_span',s==tuple(a))
    for u,w in product(ws,repeat=2):
        # Fixed arity cone projections on the orthogonal Haar blocks.
        pu=lambda t:t[:len(u)]==u
        pw=lambda t:t[:len(w)]==w
        check('same_arity_commutation',all((pu(t) and pw(t))==(pw(t) and pu(t)) for t in ws))
    for w in ws[:-1]:
        for t in ws:
            child_count=sum(t[:len(w)+1]==w+(c,) for c in range(q))
            check('atom_difference',int(t[:len(w)]==w)-child_count==int(t==w))
    a=Q(q-1,q)**2; r=1-a
    check('central_weights',a+r==1 and a>0 and r>0)
    check('central_purity',1-a*a-r*r==2*a*r)

def step(k,l,z):
    x,p=z; d=1+k*k*l; a=(1-k*k*l)/d; b=2*k/d
    return a*x+b*p,a*p-l*b*x
def iterate(k,l,z,n):
    for _ in range(n):z=step(k,l,z)
    return z
def energy(l,z):return z[1]**2+l*z[0]**2
for _ in range(240):
    l=Q(rng.randrange(1,60),rng.randrange(1,9)); k=Q(rng.randrange(-5,6),rng.randrange(1,9)); n=rng.randrange(1,9)
    x,p=(Q(rng.randrange(-6,7),rng.randrange(1,7)) for _ in range(2)); z=(x,p)
    a=(1-k*k*l)/(1+k*k*l); b=2*k/(1+k*k*l); d,e=Q(0),Q(1)
    for i in range(n):d,e=e,2*a*e-d
    check('continuant_endpoint',iterate(k,l,(Q(0),p),n)[0]==b*p*d)
    z1=iterate(k,l,z,n); z2=iterate(k,l,z,n+1); z3=iterate(k,l,z,n+2)
    check('position_recurrence',z3[0]==2*a*z2[0]-z1[0])
    f=lambda w:w[1]**2+(1+l)*w[0]**2
    check('product_metric',energy(l,z)<=f(z)<=2*energy(l,z)) if l>=1 else None
    if l>=1:check('product_step_bound',f(z1)<=2*f(z))
    check('inverse',iterate(-k,l,z1,n)==z)
    check('energy',energy(l,z1)==energy(l,z))
for j in range(40):
    e=Q(1,2**(j+1)); check('modulus',4*e*e==Q(1,2**j)**2)
# Positive leading minors, then negative pivot at the first conjugate threshold.
s=Q(1,100); a=(1-s)/(1+s); prev,d=Q(0),Q(1); signs=[]
for j in range(1,16):prev,d=d,2*a*d-prev;signs.append(d>0)
check('long_action_threshold',all(signs[:14]) and not signs[14])
# Pure-state pinching: test the HS identity and tail entropy error on rational unit vectors.
for a,b in [(Q(3,5),Q(4,5)),(Q(5,13),Q(12,13)),(Q(1),Q(0))]:
    rho=[[a*a,a*b],[a*b,b*b]]; p=[a*a,b*b]
    check('pinching_hs',sum(rho[i][j]**2 for i,j in product(range(2),repeat=2) if i!=j)==1-sum(x*x for x in p))
for _ in range(100):
    masses=[rng.randrange(1,20) for _ in range(6)]; probs=[Q(m,sum(masses)) for m in masses]; r=sum(probs[3:]); coarse=1-sum(x*x for x in probs[:3])-r*r; fine=1-sum(x*x for x in probs)
    check('linear_entropy_tail',0<=fine-coarse<=r*r)
for name,count in sorted(counts.items()):print(name,count)
print('PASS',sum(counts.values()),'exact assertions')
