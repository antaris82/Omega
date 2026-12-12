"""Exact regular-sector model; not a Lean or named-carrier test."""
from fractions import Fraction as F
from random import Random
from itertools import product
rng = Random(8384)
counts = dict(offset=0, detail=0, reconstruction=0, extension=0)
def check(kind, condition):
    if not condition:
        raise AssertionError(kind)
    counts[kind] += 1
for t in range(2, 8):
    for bits in product((0, 1), repeat=t):
        c = -F(sum(bits), t)
        for i in range(t):
            f = bits[i] + c
            check('offset', c*c <= 1)  # root, m=0, k=0
            for m in range(1, 9):
                r = F(1, t**m)
                un = -F(bits[i]); um = -f*(1-r)
                check('offset', un-um == c-f*r)
                check('offset', (un-um-c)**2 <= F(1, 2**m))
for q,N in ((2,0),(2,1),(2,5),(3,3),(4,3),(5,2)):
    for _ in range(12):
        r = F(1,q)
        w={():F(0)}; U={(): F(rng.randint(-6,6),rng.randint(1,5))}
        levels=[[()]]
        for k in range(N+2):
            levels.append([v+(i,) for v in levels[-1] for i in range(q)])
            for v in levels[k]:
                if k < N:
                    flows=[F(rng.randint(-8,8),rng.randint(1,5)) for _ in range(q-1)]
                    flows.append(w[v]-sum(flows))
                else:
                    flows=[r*w[v]]*q
                for i,flow in enumerate(flows):
                    u=v+(i,); w[u]=flow; U[u]=U[v]-flow
        h={v: U[v]-w[v]/(q-1) for v in U}
        # Independently recover the boundary means from the finite leaf data.
        means={v:h[v] for v in levels[N]}
        for k in reversed(range(N)):
            for v in levels[k]:
                means[v]=r*sum(means[v+(i,)] for i in range(q))
        d={v:means[v]-means[v[:-1]] for v in means if v}
        check('detail', means[()]==U[()])
        for k in range(N):
            for v in levels[k]:
                check('detail', means[v]==h[v])
                check('detail', sum(d[v+(i,)] for i in range(q))==0)
                for i in range(q):
                    u=v+(i,)
                    check('detail', d[u]==(w[v]-q*w[u])/(q-1))
        for k,level in enumerate(levels):
            for v in level:
                lift=means[()]+sum(d[v[:j]]*(1-r**(k-j+1)) for j in range(1,min(N,k)+1))
                check('reconstruction', lift==U[v])
                if k>N:
                    check('extension', h[v]==h[v[:N]])
                    check('extension', w[v]==w[v[:N]]*r**(k-N))
        for v in levels[N]:
            tail=sum(q**j*(w[v]*r**j)**2 for j in range(1,3))
            check('extension', w[v]**2/(q-1)-tail==w[v]**2*r**2/(q-1))
print('PASS regular-sector model',counts,'total',sum(counts.values()))
