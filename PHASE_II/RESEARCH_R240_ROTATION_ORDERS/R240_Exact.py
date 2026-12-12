from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import sympy as S
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'RESEARCH_R228_P55_CLASSIFICATION'))
from R228_IndependentDirichlet import check

def lam(p,q,k):
    return F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))

for p,q,k,Ns in [(2,4,1,range(2,5)),(2,6,2,range(3,6))]:
    vals=[check(p,q,k,N) for N in Ns]
    L=lam(p,q,k)
    assert all(0<x<L for x in vals)
    assert all(a<b for a,b in zip(vals,vals[1:]))
    # Explicit harmonic model from the existing radial profile.
    delta=F(p-1,q-1)
    def val(w):
        m=next((i for i,j in enumerate(w) if j>=p),len(w))
        return 1-F(1,p**m)+delta*F(1,q**len(w))
    for n in range(5):
        for w in product(range(q),repeat=n):
            x=val(w)
            assert sum(val(w+(j,))-x for j in range(q))+(val(w[:-1])-x if w else 0)==0
    assert (1-delta)*sum(F(1,p**(2*j)) for j in range(1,k+1))==L

# Rational traces: reduced denominator propagation; finite rational sample only.
for a,d in [(-3,2),(-4,3),(-7,5),(1,3),(5,7)]:
    x,y=2,a
    from math import gcd
    assert gcd(a,d)==1
    for n in range(1,151):
        assert gcd(y,d)==1 and y!=2*d**n
        x,y=y,a*y-d*d*x

# Exact finite search supports (but is not the proof of) the algebraic classification.
found=[]
for p in range(2,10):
    for q in range(p+1,65):
        for k in range(1,13):
            L=lam(p,q,k)
            assert 0<L<F(1,3)
            if (4*L-2).denominator==1:
                found.append((p,q,k,L))
assert found==[(2,6,2,F(1,4))]
# Exact order-three coordinate model and collapse of parity in the odd cycle.
L=S.diag(1,-1); c=-S.Rational(1,2); s=S.sqrt(3)/2
T=S.Matrix([[c,-s],[s,c]])
assert S.simplify(T**3)==S.eye(2)
assert T!=S.eye(2) and S.simplify(T**2)!=S.eye(2)
assert S.simplify(L*T**4-L*T)==S.zeros(2)
assert S.simplify((T.T**2)*L*T**2-L*T)==S.zeros(2)
print('EXACT model: independent finite Dirichlet cuts (6), two radial harmonic profiles, 750 integer recurrence steps, conditional exceptional angle (2,6,2).')

count=0
for f in Path(__file__).resolve().parent.glob('*.lean'):
    for line in f.read_text().splitlines():
        if line.startswith('private theorem r240_alg_'):
            _,eq=line.split(') : ',1)
            l,r=eq.removesuffix(' :=').split(' = ')
            parse=lambda v:S.sympify(v.replace('𝟙','1').replace('𝟘','0'),locals={c:S.Symbol(c) for c in 'abcdefghijklmnopqrstuvwxyz'})
            assert S.expand(parse(l)-parse(r))==0,(f.name,line)
            count+=1
assert count==11
print('EXACT',count,'scalar statements parsed from actual Lean source')

# Concrete depth-two ancestor witness, using the actual binary Haar profile.
def eta(w):
    n=len(w)
    U0=F(0) if not w else (1 if w[0]==0 else -1)*(1-F(1,2**n))
    U1=F(0) if n<2 or w[0]!=0 else (1 if w[1]==0 else -1)*(1-F(1,2**(n-1)))
    return U0/4+U1/2
assert eta((0,0))==F(7,16)
count=0
for n in range(13):
    for w in product(range(2),repeat=n):
        E=F(1,2**n)
        if n>=2 and w[:2]==(0,0):
            m=n-2
            assert eta(w)-eta((0,0))==F(5,16)*(1-F(1,2**m))
            Qeta=F(5,16)*(1-F(1,2**m)+F(1,5)*F(1,6**m)-F(1,5))
        else:
            Qeta=F(0)
        target=F(1,4)*(eta(w)+F(1,4))
        error=Qeta-target
        assert abs(error)<=E
        if n>=2 and w[:2]==(0,0):
            assert error==-F(15,16)*E+F(1,16)*F(1,6**(n-2))
        count+=1
print('EXACT depth-two witness and binary trace bound:',count,'words')
