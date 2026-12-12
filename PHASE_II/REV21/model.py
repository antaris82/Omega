"""Finite regression probes of unary fraction images and levelwise label maps."""
from fractions import Fraction
from itertools import product, permutations
import json
raw=0; equiv=0
for D in range(1,21):
    for A in range(-30,31):
        p,q=max(A,0),max(-A,0)
        m,n,k=p+D,q+D,q
        admissible=len({m,n,k})==3 and n>k
        assert admissible == (A!=0 and A!=-D)
        if admissible:
            assert (m-n,n-k)==(A,D)
        raw+=1
        for scale in range(1,8):
            assert (Fraction(A,D) not in (0,-1)) == (A*scale!=0 and A*scale!=-D*scale)
            equiv+=1
prefixes=0
for k in range(6):
    for w in product(range(4),repeat=k):
        # word convention: latest symbol first; positions start at zero
        def r(n): return w[k-1-n] if n<k else 0
        def s(n): return w[k-1-n] if n<k else n
        B=max((0,*w))+1
        assert tuple(r(n) for n in reversed(range(k)))==w
        assert tuple(s(n) for n in reversed(range(k)))==w
        assert all(r(n)<B for n in range(k+9))
        for b in range(9):
            n=max(b,k)
            assert s(n)>=b
        prefixes+=1
perms=0
for p in permutations(range(3)):
    fixed={i for i in range(3) if p[i]==i}
    # Test all length-four words as binary digit observations under each marking.
    for c in range(3):
        invariant=all(tuple(x==c for x in w)==tuple(p[x]==c for x in w)
                      for w in product(range(3),repeat=4))
        assert invariant==(c in fixed)
        perms+=1
p=(1,0,2)
assert {a for a in range(3) if p[a]==a}=={2}
print(json.dumps(dict(raw_fraction_cases=raw,equivalent_fraction_checks=equiv,
                      prefix_cases=prefixes,permutation_marking_checks=perms,
                      scope='finite regression, not a test of general FanPrinciple'), ensure_ascii=False))
