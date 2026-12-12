from fractions import Fraction as F
from itertools import product

word_checks = 0
for q in range(2, 5):
    for N in range(1, 5):
        words = list(product(range(q), repeat=N))
        for k in range(N+1):
            for mu in product(range(q), repeat=k):
                assert F(sum(w[-k:] == mu if k else True for w in words), len(words)) == F(1,q**k)
                word_checks += 1
print('Exact finite word-frequency checks:',word_checks)
bound_checks=0
for m in range(2, 20):
    r2=F(1,m)
    expected=F(m-1,m+1)
    for N in range(1,20):
        s=(1-r2)**2*sum((r2**(2*i) for i in range(N)),F(0))
        assert expected-s == expected*r2**(2*N)
        bound_checks += 1
print('Exact geometric-series bookkeeping checks:',bound_checks)
print('LIMIT: counts and rational identities only; no infinite state, response, KMS or kernel verdict.')
