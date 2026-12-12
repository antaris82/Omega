from fractions import Fraction as F
from itertools import product
# Rational majorants, with the displayed derivation in RESEARCH_FINDINGS.md.
assert F(17,24)**2>=F(1,2)
assert F(5,12)**2>=F(1,6)
assert F(7,18)**2>=F(4,27)
assert F(12,5)*(1-F(7,12))==1 and F(7,12)**2>=F(1,3)
assert F(12,5)*(1+F(5,12))==F(17,5)
assert 1+F(7,18)+F(6,7)<=F(9,4)
assert F(5,7)**2>=F(1,2)
assert (F(9,4)+F(17,7))**2<=22
assert 2*(2*6+22+1)==70
assert 15**2>=70*3 and 12**2>=70*2
for p in range(2,128):
 assert F((p-1)**2,p**3)<=F(4,27)
 assert all(F(p-1,p)**2*F(1,p)**n<=F(1,4)*F(1,2)**n for n in range(2,7))
 # Exact same-anchor mixed weighted Gram. The radial-arm product is p/(p-1).
 for r in range(2,p):
  for c in (0,r-1,r):
   dot=sum((F(i==c)-F(1,p))*(F(i==c)-F(1,r)) for i in range(r)) if c<r else 0
   ip=F(p-1,p)*F(r-1,r)*F(p,p-1)*dot
   assert ip==(F(r-1,r)**2 if c<r else 0)
# Countermodel: identical static inverse moment, mass and first positive moment.
lo,hi=F(1,7),F(1,2);wl,wh=F(7,15),F(8,15)
assert wl+wh==1 and wl*lo+wh*hi==F(1,3) and wl*lo**2+wh*hi**2==F(1,7)
assert wl/lo+wh/hi==F(13,3)
print('PASS: rational constants, mixed F_p Gram, and matched finite-moment countermodels.')
