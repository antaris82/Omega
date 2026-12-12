from fractions import Fraction as F
from itertools import product
from random import Random

# Finite rooted stand-in, NOT a model of the rootless Omega global response.
# Tests only the exact algebraic edge/gauge identities used in G749.
rng=Random(29)
tests=0
for b,depth,reps in [(1,6,200),(2,5,180),(3,4,130),(4,3,110)]:
    words=[()]
    for n in range(1,depth+1):
        words += list(product(range(b),repeat=n))
    edges=[w for w in words if w]
    for trial in range(reps):
        g={e:F(rng.randint(-15,15),rng.randint(1,11)) for e in edges}
        V={():F(0)}
        for n in range(1,depth+1):
            for e in edges:
                if len(e)==n:
                    V[e]=V[e[:-1]]-g[e]
        a,beta=rng.choice(words),rng.choice(words)
        UA={v:V[v]-V[a] for v in words}
        UB={v:V[v]-V[beta] for v in words}
        assert UA[a]==0 and UB[beta]==0
        assert all(UA[e[:-1]]-UA[e]==g[e] for e in edges)
        assert all(UB[e[:-1]]-UB[e]==g[e] for e in edges)
        assert all(UA[e]-UA[e[:-1]]==UB[e]-UB[e[:-1]] for e in edges)
        assert all(UB[v]==UA[v]-UA[beta] for v in words)
        assert all(UA[v]==UB[v]-UB[a] for v in words)
        E=F(0)
        for e in edges:
            E+=g[e]*g[e]
            assert E>=0
        assert E==sum(((UA[e[:-1]]-UA[e])**2 for e in edges),F(0))
        assert E==sum(((UB[e[:-1]]-UB[e])**2 for e in edges),F(0))
        tests+=1
print('PASS finite rational gauge/gradient surrogate cases',tests)
