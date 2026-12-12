"""Exact countercheck of the derived cross-station channel; no Lean claim."""
from fractions import Fraction as F
from itertools import product

def eta(w):
    return {w[:k]:F(1 if w[k]=='0' else -1,2**(len(w)-k-1)) for k in range(len(w))}
def dot(x,y):
    return sum((v*y.get(k,0) for k,v in x.items()),F(0))
def energy(f):
    return F(f-2,4*(f-1))
def words(n):
    return [''.join(w) for w in product('01',repeat=n)]
checks=0
banks=0
for a in ['', '0','10','011','1110']:
    gamma=dot(eta(a),eta(a))/4-1
    assert gamma == -F(2+F(1,4**len(a)),3)
    for n in range(6):
        d=2**n
        left=[eta(a+'0'+s) for s in words(n)]
        right=[eta(a+'1'+s) for s in words(n)]
        for u in left:
            for v in right:
                assert dot(u,v)==gamma/F(d*d)
                checks+=1
        for f,g in [(3,3),(4,4),(5,7),(100,500)]:
            c,e=energy(f),energy(g)
            # The compressed block is rank one; its squared singular value
            # is the squared Frobenius norm in the orthonormal profile bases.
            kappa_sq=sum((4*dot(u,v)**2*c*e for u in left for v in right),F(0))
            assert kappa_sq == 4*gamma**2*c*e/(d*d)
            assert kappa_sq < F(1,4*d*d)
            if f==g==4:
                assert kappa_sq == gamma**2/F(9*d*d)
            banks+=1
print('PASS',checks,'exact opposite-bank Gram entries')
print('PASS',banks,'exact squared channel norm checks; uniform and mixed partner widths')
print('The fixed-bank lower bound is analytical, not a test of unrestricted primitive words.')
