from fractions import Fraction as Q
from random import Random

rng = Random(149)
checks = 0

def check(p):
    global checks
    assert p
    checks += 1

def eps(k):
    return Q(1, 2**k)

def energy(g, edges):
    return sum((g[e]**2 for e in edges), Q(0))

# Every finite cut has an exhaustion cover, and all finite sample energies
# are bounded by full energy. Samples neither create nor use a real-name oracle.
for trial in range(60):
    n = rng.randrange(1, 70)
    g = [Q(rng.randrange(-20,21),2**rng.randrange(1,12)) for _ in range(n)]
    if trial % 13 == 0:
        g = [Q(0)]*n
    s = [energy(g, range(j)) for j in range(n+1)]
    E = s[-1]
    for _ in range(10):
        F = set(rng.sample(range(n), rng.randrange(n+1)))
        j = 1 + max(F, default=-1)
        check(F <= set(range(j)))
        check(energy(g,F) <= s[j] <= E)
    for k in range(8):
        t, h = eps(k+2), eps(k+1)
        # Upper bound obtained from an approximation of exact E.
        for eerr in (-eps(k+4),Q(0),eps(k+4)):
            upper = E + eerr + eps(k+4)
            check(E <= upper <= E+eps(k+3))
            # Prefix approximations may over/underestimate and need not
            # themselves be monotone. The success test remains sound.
            for variant in (-1, 0, 1, 2):
                a = [x + t * (variant if variant != 2 else (-1)**j) for j,x in enumerate(s)]
                hits = [upper <= x+h for x in a]
                check(hits[-1])
                j = next(i for i,hit in enumerate(hits) if hit)
                check(all(not v for v in hits[:j]))
                check(upper <= s[j]+eps(k))
                check(E-s[j] <= eps(k))
                for _ in range(3):
                    F = set(rng.sample(range(n), rng.randrange(n+1)))
                    check(energy(g,F-set(range(j))) <= eps(k))
                for m in range(len(s)):
                    if upper <= s[m]+t:
                        check(hits[m])
        # Reverse construction: a sharp prefix plus an approximate scalar
        # yields rational upper data and correct global energy gap.
        j = next(i for i,x in enumerate(s) if E-x <= h)
        for err in (-t,Q(0),t):
            upper = s[j]+err+t+h
            check(E <= upper <= s[j]+eps(k))
# Strictly local comparisons alone cannot ensure a rest-energy bound.
check(Q(0) <= Q(0)+eps(3) and Q(2) > eps(3))
# Boolean first-hit algorithm, including zero and nonmonotone predicates.
for n in range(1,65):
    for first in range(n):
        bits = [False]*first+[True]+[bool(rng.getrandbits(1)) for _ in range(n-first-1)]
        i = next(i for i,b in enumerate(bits) if b)
        check(i == first and bits[i] and not any(bits[:i]))
print(f'PASS R149: {checks} exact rational/Boolean model checks (cofinal cuts, two-sided threshold error, minimal search, upper data).')
print('Finite models only; no verification of Lean elaboration, execution, or universal statements.')
