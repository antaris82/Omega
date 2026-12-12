from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(133)
counts={}
def check(group, cond):
    assert cond, group
    counts[group]=counts.get(group,0)+1

for q in range(1,13):
    for H in range(31):
        p=lambda j: Q(1,q**(j+1)) if j<=H else Q(0)
        value=(1-p(0))**2+sum(q**(j+1)*(p(j)-p(j+1))**2 for j in range(H+1))
        target=Q(q-1,q)+Q(1,q**(H+2))
        check('geometric_variation_exact',value==target)
        check('lower_bound',value>=Q(q-1,q))
        if q>=2:
            check('explicit_error_modulus',value<=Q(q-1,q)+Q(1,2**H))
        else:
            check('unary_geometric_profile_not_sharp',value==1)

for q in range(2,5):
    for n in range(1,4):
        for H in range(1,5):
            v=tuple(rng.randrange(q) for _ in range(n))
            a=[Q(rng.randrange(-5,6)) for _ in range(q)]
            b=[Q(rng.randrange(-5,6)) for _ in range(q-1)]
            b.append(-sum(b))
            def U(w):
                return a[w[0]]*(1-Q(1,q**len(w))) if w else Q(0)
            def V(w):
                if w[:n]!=v or len(w)<=n: return Q(0)
                suffix=w[n:]
                return b[suffix[0]]*(1-Q(1,q**len(suffix)))
            def drop(f,e): return f(e[0])-f(e[0]+(e[1],))
            cut={(v+w,c) for j in range(H) for w in product(range(q),repeat=j) for c in range(q)}
            exterior={((),c) for c in range(q)}
            pool=list(sorted(cut|exterior))
            for _ in range(12):
                F=set(rng.sample(pool,rng.randrange(len(pool)+1)))
                G=F|cut
                cross=sum(drop(U,e)*drop(V,e) for e in G)
                check('cofinal_cross_zero',cross==0)
                E=lambda f,S: sum(drop(f,e)**2 for e in S)
                W=lambda w:U(w)+V(w)
                check('cofinal_energy_additivity',E(W,G)==E(U,G)+E(V,G))
                check('probe_monotonicity',E(W,F)<=E(W,G))
# A nonzero individual cross term despite exact zero on the complete inner cut.
q=2; a=(Q(1),Q(-1)); b=a
u=lambda w: a[w[0]]*(1-Q(1,2**len(w))) if w else Q(0)
v=lambda w: b[w[1]]*(1-Q(1,2**(len(w)-1))) if len(w)>1 and w[0]==0 else Q(0)
check('partial_probe_counterexample',(u((0,))-u((0,0)))*(v((0,))-v((0,0)))!=0)

for q in range(2,5):
    for n in range(4):
        words=list(product(range(q),repeat=n))
        for _ in range(60):
            f=[Q(rng.randrange(-3,4)) for w in words]
            g=[Q(rng.randrange(-3,4)) for w in words]
            d=[x-y for x,y in zip(f,g)]
            pair=lambda x,y: sum(a*b for a,b in zip(x,y))/len(words)
            check('finite_pair_separation', (pair(d,d)==0)==(f==g))
            check('polarized_difference',pair(d,d)==pair(f,f)-2*pair(f,g)+pair(g,g))
print('Exact finite rational model checks (not Lean):')
for k,v in counts.items(): print(k,v,'PASS')
print('TOTAL',sum(counts.values()),'PASS')
