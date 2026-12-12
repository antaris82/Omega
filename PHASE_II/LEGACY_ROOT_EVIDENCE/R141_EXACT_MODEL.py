from fractions import Fraction as Q
from random import Random

counts = {}
def check(group, condition):
    assert condition, group
    counts[group] = counts.get(group, 0) + 1

def amp(n):
    return Q(1, 2**(n//2))

def eps(n):
    return Q(1, 2**n)

# Binary full-level balanced coefficients, without materializing exponentially many words.
# At level n+1 there are 2**(n+1) coefficients of absolute value a_n;
# each has weight 2**(-n-1). The weighted level mass is a_n**2.
base = [Q(0)]
form = [Q(0)]
for n in range(129):
    a = amp(n)
    layer = a*a
    energy = 2**n * layer
    check('amplitude square bounds', eps(n) <= layer <= 2*eps(n))
    check('two-level recursion', amp(n+2) == a/2)
    check('weighted level normalization', 2**(n+1)*eps(n+1)*layer == layer)
    check('energy contribution', energy == (1 if n%2==0 else 2))
    base.append(base[-1]+layer)
    form.append(form[-1]+layer+energy)
    check('form partial-sum lower bound', form[-1] >= n+1)
    check('boundary partial-sum upper bound', base[-1] < Q(8,3))
for i in range(40):
    for m in range(31):
        j=i+m
        check('boundary Cauchy tail', 0 <= base[j]-base[i] <= 4*(eps(i)-eps(j)))

# Independently check cut calculus on finite sparse rational word codes.
rng=Random(141)
for q in range(2,7):
    for case in range(32):
        p={}
        r={}
        for _ in range(30):
            w=tuple(rng.randrange(q) for _ in range(rng.randrange(7)))
            p[w]=Q(rng.randrange(-7,8),rng.randrange(1,8))
            r[w]=Q(rng.randrange(-7,8),rng.randrange(1,8))
        def rate(w): return (q-1)*q**(len(w)-1) if w else 0
        def pair(a,b,weighted):
            return sum((Q(1,q**len(w))*(1+rate(w) if weighted else 1)*a.get(w,0)*b.get(w,0) for w in a.keys()|b.keys()),Q(0))
        for H in range(7):
            cut=lambda a:{w:v for w,v in a.items() if len(w)<=H}
            c=cut(p); s={w:p[w]-c.get(w,0) for w in p}
            for weighted in (False,True):
                check('cut symmetry',pair(c,r,weighted)==pair(p,cut(r),weighted))
                check('cut orthogonality',pair(c,s,weighted)==0)
                check('cut Pythagoras',pair(p,p,weighted)==pair(c,c,weighted)+pair(s,s,weighted))
                check('cut contraction',pair(c,c,weighted)<=pair(p,p,weighted))
            check('cut idempotence',cut(c)==c)
            D=lambda a:{w:rate(w)*v for w,v in a.items()}
            check('cut spectral commutation',cut(D(p))==D(c))
            if H>=max(map(len,p)):
                check('eventual fixing of finite support', c==p)
print('Exact rational finite models; not Lean proofs.')
for label,count in counts.items(): print(f'PASS {label}: {count}')
print('TOTAL PASS',sum(counts.values()))
