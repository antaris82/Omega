"""Independent exact model, not a Lean proof or a general Haar closure result."""
from fractions import Fraction as F
from itertools import product
import sympy as S

# Normalized radial boundary profile F(m)=1-p**(-m). All symbolic rational
# identities hold for integer 2 <= p < q, m >= 0; x=p**(-m), y=q**(-m).
p,q,x,y=S.symbols('p q x y',positive=True)
a=(q-p)/(q-1); delta=(p-1)/(q-1)
alpha=a*(p-1)*x/p; beta=-p*alpha/(q-p)
assert S.cancel(p*alpha+(q-p)*beta)==0
assert S.cancel(delta+a*(1-x)+beta-(1-x))==0
# Haar-block energy per level, independent from primitive edge accounting.
block=S.cancel((p*alpha**2+(q-p)*beta**2)*(1-1/q)/x)
assert S.cancel(block-((p-1)**2*(q-p)/(p*(q-1))*x))==0
# At depth m all q-edges have drop B, except the p-ary prefix edges which
# have drop B-A. Counts are q**(m+1)=q/y and p**(m+1)=p/x.
A=(p-1)*x/p; B=(p-1)*y/q
edge_shell=S.cancel(q/y*B**2+p/x*((A-B)**2-B**2))
assert S.cancel(edge_shell-(p-1)**2*(x/p-y/q))==0
energy1=S.cancel((p-1)**2*(1/(p-1)-1/(q-1)))
energy2=S.cancel((p-1)**2*(q-p)/(p*(q-1))/(1-1/p))
assert S.cancel(energy1-energy2)==0
assert S.cancel(energy1-(p-1)*(q-p)/(q-1))==0
# General p,q,k rank-one angle from the balanced-amp evaluation functional.
z=S.symbols('z') # z=p**(-2k)
lam=S.cancel(energy1*(1-z)/(p*p-1))
assert S.cancel(lam-(q-p)*(1-z)/((p+1)*(q-1)))==0
assert S.cancel(lam.subs({p:2,z:S.Rational(1,4)})-(q-2)/(4*(q-1)))==0
# Binary original P55 amplitudes are half of the normalized radial amplitudes.
form_coeff=S.cancel(((p*alpha**2+(q-p)*beta**2)/x/4).subs(p,2)/x)
assert S.cancel(form_coeff-q*(q-2)/(8*(q-1)**2))==0
assert S.cancel(S.Rational(1,8)-form_coeff-1/(8*(q-1)**2))==0

word_checks=0; energy_checks=0; rank_checks=0
for P in range(2,6):
 for Q in range(P+1,P+4):
  d=F(P-1,Q-1); aa=1-d
  def amp(m,j):
   al=aa*F(P-1,P**(m+1))
   return al if j<P else -F(P,Q-P)*al
  def lift(w):
   n=len(w); val=d
   for m,j in enumerate(w):
    val+=amp(m,j)*(1-F(1,Q**(n-m)))
    if j>=P: break
   return val
  def closed(w):
   n=len(w); m=next((j for j,c in enumerate(w) if c>=P),n)
   return 1-F(1,P**m)+d*F(1,Q**n)
  assert lift(())==d
  for n in range(4):
   shell=F(0)
   for w in product(range(Q),repeat=n):
    h=lift(w); assert h==closed(w)
    kids=[lift(w+(j,)) for j in range(Q)]
    assert sum(v-h for v in kids)+(lift(w[:-1])-h if n else 0)==0
    shell+=sum((v-h)**2 for v in kids)
    word_checks+=1
   assert shell==(P-1)**2*(F(1,P**(n+1))-F(1,Q**(n+1)))
   energy_checks+=1
  Ew=F((P-1)*(Q-P),Q-1)
  for K in range(1,5):
   # Evaluate all directions along a sample marked path, with a separate
   # (p-1)-dimensional balanced amplitude block at each ancestor.
   gram0=S.Rational(P-1,P)*(S.eye(P-1)+S.ones(P-1,P-1))
   E=S.diag(*([gram0]*K)); coeff=[]
   for j in range(K):
    c=j%P
    coeff.extend([S.Rational(1,P**(K-j))*((i==c)-(c==P-1)) for i in range(P-1)])
   L=S.Matrix(coeff); eta=E.inv()*L
   C=S.Rational(Ew.numerator,Ew.denominator)*eta*L.T
   expected=F(Q-P,(P+1)*(Q-1))*(1-F(1,P**(2*K)))
   l=S.Rational(expected.numerator,expected.denominator)
   assert E*C==C.T*E
   assert C.rank()==1 and C.trace()==l
   assert C*eta==l*eta and C*C==l*C
   assert (L.T*eta)[0]==sum(S.Rational(1,P**(2*r)) for r in range(1,K+1))
   rank_checks+=1
print('EXACT symbolic formulas; independent Haar-block / primitive-edge energies agree')
print(f'PASS {word_checks} word/harmonic cases; {energy_checks} edge-shell energy checks; {rank_checks} finite ancestor-rank matrices')
print('Binary q=3..6:',[F(Q-2,4*(Q-1)) for Q in range(3,7)])
print('p=2, q=3, k=1..4:',[F(1,6)*(1-F(1,4**k)) for k in range(1,5)])
print('Model only: global image decomposition and all generalized trace identifications are not Lean-proved.')
