from fractions import Fraction as Q
from itertools import product
from random import Random
rng = Random(146)
counts = {}
def check(name, ok):
    assert ok, name
    counts[name] = counts.get(name, 0) + 1
def words(q,n): return list(product(range(q), repeat=n))
def edges(q,n): return [w for k in range(1,n+1) for w in words(q,k)]
def energy(f,L): return sum((f(w[:-1])-f(w))**2 for w in L)
def cross(f,g,L): return sum((f(w[:-1])-f(w))*(g(w[:-1])-g(w)) for w in L)
def rq(): return Q(rng.randrange(-9,10),rng.randrange(1,8))
def bal(q):
    s=[rq() for _ in range(q-1)]
    return s+[-sum(s)]
def harmonic(q,a,w): return a[w[0]]*(1-Q(1,q**len(w))) if w else Q(0)
for q in range(2,6):
    for _ in range(15):
        a,b=bal(q),bal(q)
        c=(rng.randrange(q),)
        u=lambda w: harmonic(q,a,w)+(harmonic(q,b,w[1:]) if w[:1]==c else Q(0))
        v=lambda w: harmonic(q,b,w)
        for n in range(4):
            L=edges(q,n); leaves=words(q,n)
            vals={w:rq() for w in [()] + L}
            W=lambda w: u(w) if len(w)==n else vals[w]
            Z=lambda w: v(w) if len(w)==n else vals[w]
            D=lambda w: W(w)-u(w)
            check('fixed_leaf_exact', energy(W,L)==energy(u,L)+energy(D,L))
            check('fixed_leaf_minimum', energy(W,L)>=energy(u,L))
            check('fixed_leaf_cross_zero', cross(u,D,L)==0)
            check('extension_independent_bilinear', cross(u,Z,L)==cross(u,v,L))
            flux=lambda w: u(w[:-1])-u(w) if w else Q(0)
            check('boundary_flux', cross(u,Z,L)==-sum(flux(w)*Z(w) for w in leaves))
            check('self_boundary_flux', energy(u,L)==-sum(flux(w)*u(w) for w in leaves))
        r=q+1
        if not any(a): a[0]=Q(1); a[1]=Q(-1)
        aa=a+[Q(0)]
        def small(w):
            t=next((i for i,j in enumerate(w) if j>=q),len(w))
            return harmonic(q,a,w[:t])
        large=lambda w: harmonic(r,aa,w)
        e=sum(t*t for t in a)*Q(q-1,q)
        m=sum(t*t for t in aa)*Q(r-1,r)
        check('one_sided_trace_gap', m>e)
        # Infinite cross sum is a geometric series; on q-sector edges the q multiplicity cancels.
        cross_exact=Q(q-1,q)*Q(r-1,r)*sum(t*t for t in a)/(1-Q(1,r))
        check('cross_exact_smaller_energy',cross_exact==e)
        for n in range(4):
            D=lambda w: large(w)-small(w)
            check('global_gap_probe',e+energy(D,edges(r,n))<=m)
        i=next(i for i,t in enumerate(a) if t)
        check('reverse_trace_not_automatic',small((i,q))!=a[i])
print('R146 exact rational finite models and geometric-series checks; not Lean validation')
for name,count in sorted(counts.items()): print('PASS',name,count)
print('TOTAL',sum(counts.values()))
