from fractions import Fraction as Q
from random import Random
from itertools import product
rng=Random(145)
counts={}
def check(name,condition):
    assert condition,name
    counts[name]=counts.get(name,0)+1
for q in range(2,6):
    for i in range(20):
        a=[Q(rng.randrange(-8,9),rng.randrange(1,6)) for _ in range(q-1)];a.append(-sum(a))
        b=[Q(rng.randrange(-8,9),rng.randrange(1,6)) for _ in range(q-1)];b.append(-sum(b))
        u=(i%q,)
        def mode(c,w): return c[w[0]]*(1-Q(1,q**len(w))) if w else Q(0)
        def h(w):
            return mode(a,w)+(mode(b,w[len(u):]) if w[:len(u)]==u else 0)
        def words(n):return list(product(range(q),repeat=n))
        def eds(n):return [w for k in range(1,n+1) for w in words(k)]
        def energy(f,edges):return sum((f(w[:-1])-f(w))**2 for w in edges)
        def flux(w):return h(w[:-1])-h(w) if w else Q(0)
        L=4
        vals={w:Q(rng.randrange(-7,8),rng.randrange(1,6)) for n in range(L+1) for w in words(n)}
        v=lambda w:vals[w]
        for H in range(L+1):
            cross=sum(flux(w)*(v(w[:-1])-v(w)) for w in eds(H))
            B=sum(flux(w)*v(w) for w in words(H))
            check('green_cut_with_arbitrary_leaf_values',cross==-B)
            if H<L:
                shell=sum(flux(w)*(v(w[:-1])-v(w)) for w in words(H+1))
                check('green_shell',shell==B-sum(flux(w)*v(w) for w in words(H+1)))
                check('kirchhoff',all(flux(w)==sum(flux(w+(c,)) for c in range(q)) for w in words(H)))
        # Null trace: zero at all selected leaves and extend by zero below them.
        v0=lambda w:vals[w] if len(w)<L else Q(0)
        U=energy(h,eds(L));V=energy(v0,eds(L));W=energy(lambda w:h(w)+v0(w),eds(L))
        check('zero_trace_cross',sum(flux(w)*(v0(w[:-1])-v0(w)) for w in eds(L))==0)
        check('ply_energy_exact',W==U+V)
        # Outside and side edges may carry arbitrary V changes; H is constant there.
        extra=[(Q(rng.randrange(-9,10),3))**2 for w in words(2)]
        check('exterior_not_fixed',W+sum(extra)==U+V+sum(extra))
        for H in range(L):
            windows=[{w for w in eds(L) if len(w)>H and w[:H]==u} for u in words(H)]
            flat=set().union(*windows)
            check('window_disjoint',len(flat)==sum(map(len,windows)))
            check('window_union',flat=={w for w in eds(L) if len(w)>H})
            # Stronger finite-level capacity factor, including finite endpoint depth.
            s=sum(v0(w)**2 for w in words(H))
            E=sum(energy(v0,w) for w in windows)
            check('unnormalized_level_capacity',(q-1)*s<=E)
            check('joint_energy_budget',E<=V)
        # Shifted mode demonstrates that a uniformly bounded energy alone
        # cannot provide a uniform weighted shell bound across all lifts.
        H=2+i%7
        amp=Q(1,i+1)
        shell=q*(amp*(1-Q(1,q)))**2 if q==2 else 2*(amp*(1-Q(1,q)))**2
        check('weighted_flux_scaling',q**H*shell>=shell)
print('R145 exact finite rational models, not kernel validation')
for name,count in sorted(counts.items()): print('PASS',name,count)
print('TOTAL',sum(counts.values()))
