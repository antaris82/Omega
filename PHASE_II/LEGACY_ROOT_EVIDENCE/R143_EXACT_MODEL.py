from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(143)
counts={}
def ck(group,p):
    assert p,group
    counts[group]=counts.get(group,0)+1
def mean2(a):
    return sum(x*x for x in a)/len(a)
def samples(q,h):
    return list(product(range(q),repeat=h))
def amp(q):
    a=[F(rng.randrange(-8,9),rng.randrange(1,8)) for _ in range(q-1)]
    return a+[-sum(a)]
def mode(q,a,w):
    return a[w[0]]*(1-F(1,q**len(w))) if w else F(0)
def energy(q,u,h):
    return sum((u(w)-u(w[:-1]))**2 for j in range(1,h+1) for w in samples(q,j))
for q in range(2,6):
    for _ in range(40):
        k=rng.randrange(1,6); e=F(1,2**k); l=e/2
        a=[F(rng.randrange(-100,101),32) for _ in range(q)]
        b=[x+l*F(rng.randrange(-10,11),10) for x in a]
        c=[x+l*F(rng.randrange(-10,11),10) for x in b]
        ck('same_level_dyadic_triangle',mean2([x-y for x,y in zip(a,c)])<=e*e)
        ck('same_level_reverse',mean2([x-y for x,y in zip(a,b)])==mean2([y-x for x,y in zip(a,b)]))
        a0=amp(q); a1=amp(q)
        for h in range(1,5):
            vals=samples(q,h)
            u=lambda w: mode(q,a0,w)
            v=lambda w: mode(q,a1,w)
            # Exact selected-tree energy, and polarization on the same cut.
            E=sum(x*x for x in a0)*(1-F(1,q))
            ck('cut_energy_exact',energy(q,u,h)==E*(1-F(1,q**h)))
            ck('cut_energy_monotone',energy(q,u,h)>=energy(q,u,h-1))
            ck('trace_error',mean2([u(w)-a0[w[0]] for w in vals])==mean2(a0)*F(1,q**(2*h)))
            ck('stage_uniform_mean_square',mean2([u(w)-v(w) for w in vals])<=mean2([x-y for x,y in zip(a0,a1)]))
            # Interior variation on the selected finite tree, zero at depth h.
            # The incoming root edge has zero harmonic drop; only V's square is added.
            vv={w:F(rng.randrange(-4,5),3) for j in range(h) for w in samples(q,j)}
            z=lambda w:vv.get(w,F(0))
            ck('interior_cross_zero',sum((u(w)-u(w[:-1]))*(z(w)-z(w[:-1])) for j in range(1,h+1) for w in samples(q,j))==0)
            ck('variation_energy_add',energy(q,lambda w:u(w)+z(w),h)==energy(q,u,h)+energy(q,z,h))
            ck('constant_gauge_energy',energy(q,lambda w:u(w)+1,h)==energy(q,u,h))
            ck('constant_gauge_trace',mean2([u(w)+1-u(w) for w in vals])==1)
    # One common primitive edge may carry a nonzero drop in the wider sector,
    # while the smaller sector's side-constant lift must have drop zero there.
    r=q+1; a=[F(0)]*r; a[0]=-1; a[q]=1
    ck('sector_extra_edge_obstruction',mode(r,a,(q,))-mode(r,a,())!=0)
print('R143 exact rational finite models (not Lean/kernel validation):')
for name,n in sorted(counts.items()):print('PASS',name,n)
print('TOTAL',sum(counts.values()))
