#!/usr/bin/env python3
from collections import Counter
from fractions import Fraction as Q
from itertools import product

counts = Counter()

def check(group, condition):
    assert condition, group
    counts[group] += 1

basis = [tuple(int(i == k) for i in range(4)) for k in range(4)]
i, k = basis[1], basis[3]

def ham(x, y):
    a,b,c,d=x
    e,f,g,h=y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)

def conj(x):
    return x[0], -x[1], -x[2], -x[3]

def neg(x):
    return tuple(-t for t in x)

def R(j, x):
    return tuple(t if m < j else -t for m,t in enumerate(x))

def action(a,b,x):
    if b:
        x = R(1,R(3,x))
    return R(2,x) if a else x

units = [e for x in basis for e in (x,neg(x))]
for x, q in product(basis,units):
    check('primitive_R1_is_antiautomorphism', R(1,ham(q,x)) == ham(R(1,x),R(1,q)))
for a,b,c in product(range(2),repeat=3):
    q = ham(i if a else basis[0], k if b else basis[0])
    q = neg(q) if c else q
    for x in basis:
        check('all_primitive_marked_actions', action(a,b,x) == ham(q,ham(x,conj(q))))
check('one_probe_has_four_distinct_reads', len({action(a,b,(0,1,0,1)) for a,b in product(range(2),repeat=2)}) == 4)
for x in basis:
    check('visible_commutator_is_identity',action(1,0,action(0,1,action(1,0,action(0,1,x)))) == x)
    check('left_commutator_is_minus_identity',ham(i,ham(k,ham(neg(i),ham(neg(k),x)))) == neg(x))

x = {n:Q(n*n+3,n*n+7) for n in range(-9,10)}
sq = lambda xs: sum(t*t for t in xs)
for a in range(-11,12):
    for d in range(-11,a+1):
        err = sq(t for n,t in x.items() if not d <= n < a)
        check('window_two_disjoint_remainders', err == sq(t for n,t in x.items() if n >= a)
              + sq(t for n,t in x.items() if n < d))
        for t in range(-4,5):
            moved = {n+t:v for n,v in x.items() if d <= n < a}
            check('window_translate', moved == {n+t:v for n,v in x.items() if d+t <= n+t < a+t})

for size in range(3,34,2):
    dim = 4*size
    def cycle(v):
        return v[-4:] + v[:-4]
    def left(q, v):
        return tuple(t for a in range(0,len(v),4) for t in ham(q,v[a:a+4]))
    for j in range(dim):
        unit = tuple(int(a == j) for a in range(dim))
        check('four_track_odd_cycle_commutes_with_spin', cycle(left(i,unit)) == left(i,cycle(unit)))
        check('truncated_center_diagonal_check',left(i,left(i,unit)) == neg(unit))
    for M in (1, size-1, size, size+1, 3*size, 10*size):
        partial = sum(Q(1,n*n) for n in range(1,M+1) if n%size == 0)
        expected = Q(1,size*size)*sum(Q(1,r*r) for r in range(1,M//size+1))
        check('return_dirichlet_truncation_s2', partial == expected)

for group,n in counts.items():
    print(f'{group}: {n} exact checks')
print(f'PASS {sum(counts.values())} exact finite controls; not a kernel or infinite-carrier proof.')
