from fractions import Fraction as Q
from itertools import product
from random import Random
rng = Random(147)
counts = {}
def check(key, value):
    assert value, key
    counts[key] = counts.get(key, 0) + 1
def words(q,n): return list(product(range(q), repeat=n))
def allwords(q,n): return [w for k in range(n+1) for w in words(q,k)]
def energy(U,q,n): return sum((U(w)-U(w[:-1]))**2 for w in allwords(q,n) if w)
def mean_square(U,q,n): return sum(U(w)**2 for w in words(q,n))/Q(q**n)
def r(): return Q(rng.randrange(-8,9),rng.randrange(1,7))
def trace_form(f,q,n):
    # Conditional means on prefix cylinders. Energy rates from G444: (q-1)q^level.
    a={w:f(w) for w in words(q,n)}
    for k in range(n-1,-1,-1):
        for w in words(q,k): a[w]=sum(a[w+(c,)] for c in range(q))/q
    e=sum(Q(q-1,q)*sum((a[w+(c,)]-a[w])**2 for c in range(q))
          for k in range(n) for w in words(q,k))
    norm=mean_square(f,q,n)
    return norm,e
for q in range(2,6):
    for trial in range(12):
        N=4
        vals={w:r() for w in allwords(q,N)}
        vals2={w:r() for w in allwords(q,N)}
        U=lambda w:vals[w[:N]]
        V=lambda w:vals2[w[:N]]
        D=lambda w:U(w)-V(w)
        for i in range(N+1):
            A=lambda w:U(w[:i])
            B=lambda w:V(w[:i])
            C=lambda w:A(w)-B(w)
            n,e=trace_form(A,q,i)
            nb,eb=trace_form(B,q,i)
            nc,ec=trace_form(C,q,i)
            check('finite_trace_energy_contraction',e<=energy(A,q,N))
            check('difference_trace_energy_contraction',ec<=energy(C,q,N))
            check('constant_refinement_norm',trace_form(A,q,N)[0]==n)
            check('constant_refinement_energy',trace_form(A,q,N)[1]==e)
            check('trace_difference_exact_mean',nc==mean_square(C,q,N))
            for h in range(N+1):
                check('root_energy_cylinder_bound',mean_square(C,q,h)<=2*C(())**2+Q(2,q-1)*energy(C,q,N))
            for j in range(i,N+1):
                F=lambda w:U(w[:j])-U(w[:i])
                nf,ef=trace_form(F,q,N)
                tail=energy(F,q,N)
                check('tail_energy_identity',tail==energy(U,q,j)-energy(U,q,i))
                check('tail_form_bound',ef<=tail)
                check('tail_boundary_bound',nf<=Q(1,q-1)*tail)
                check('full_form_bound',nf+ef<=Q(q,q-1)*tail)
print('R147: exact rational finite regular-tree models, not Lean validation')
for key,n in sorted(counts.items()): print('PASS',key,n)
print('TOTAL',sum(counts.values()))
