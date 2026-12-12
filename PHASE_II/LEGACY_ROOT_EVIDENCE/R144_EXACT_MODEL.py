from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(144)
counts={}
def check(name,condition):
    assert condition,name
    counts[name]=counts.get(name,0)+1
for q in range(2,6):
    for i in range(24):
        a=[Q(rng.randrange(-9,10),rng.randrange(1,8)) for _ in range(q-1)]
        a.append(-sum(a))
        b=[Q(rng.randrange(-9,10),rng.randrange(1,8)) for _ in range(q-1)]
        b.append(-sum(b))
        def mode(c,w): return c[w[0]]*(1-Q(1,q**len(w))) if w else Q(0)
        for n in range(1,5):
            edges=[w for k in range(1,n+1) for w in product(range(q),repeat=k)]
            u=[mode(a,w)-mode(a,w[:-1]) for w in edges]
            v=[mode(b,w)-mode(b,w[:-1]) for w in edges]
            e=lambda xs:sum(x*x for x in xs)
            mixed=sum(x*y for x,y in zip(u,v))
            S=sum(x*y for x,y in zip(a,b))*(1-Q(1,q))
            check('bilinear_cut_exact',mixed==S*(1-Q(1,q**n)))
            check('polarization',(e([x+y for x,y in zip(u,v)])-e(u)-e(v))/2==mixed)
            check('additive_lift',all(mode([x+y for x,y in zip(a,b)],w)==mode(a,w)+mode(b,w) for w in edges))
            E=sum(x*x for x in a)*(1-Q(1,q))
            tail=E-e(u)
            check('exact_tail',tail==E/Q(q**n) and tail>=0)
            sample=[j for j in range(len(edges)) if rng.randrange(3)==0]
            core=set(sample[:len(sample)//2]); exterior=set(sample)-core
            check('disjoint_probe_budget',sum(u[j]**2 for j in exterior)<=E-sum(u[j]**2 for j in core))
            # Arbitrary finite zero-leaf perturbation of harmonic lift.
            d={w:Q(rng.randrange(-5,6),3) for k in range(n) for w in product(range(q),repeat=k)}
            z=[d.get(w,Q(0))-d.get(w[:-1],Q(0)) for w in edges]
            check('variation_recovery',e([x+y for x,y in zip(u,z)])-e(u)==e(z))
print('R144 exact rational finite models, not kernel validation')
for name,count in sorted(counts.items()):print('PASS',name,count)
print('TOTAL',sum(counts.values()))
