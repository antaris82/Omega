from fractions import Fraction as F
from sympy import Matrix, eye, sqrt, simplify, expand, diag
# Coordinates (x,y) in the real plane, exact algebraic coefficients.
L=diag(1,-1); Q=Matrix([[F(1,8),-sqrt(7)/8],[-sqrt(7)/8,F(7,8)]])
P=diag(1,0); Lp=2*Q-eye(2); T=L*Lp
H=Matrix([[sqrt(2)/4,-sqrt(14)/4],[sqrt(14)/4,sqrt(2)/4]])
zero=lambda A: all(simplify(x)==0 for x in A)
assert zero(H*H-T) and zero(H.T*L*H-Lp) and zero(L*T-Lp)
assert zero(L*T*L-T.inv())
# Similarity by diag(1,sqrt(7)) gives rational coordinates.
D=diag(1,sqrt(7)); R=(D.inv()*T*D).applyfunc(simplify)
assert all(x.is_Rational for x in R)
forms={n:L*R**n for n in range(-20,21)}
assert len({tuple(x) for x in forms.values()})==41
for n in range(-8,9):
    for k in range(-8,9):
        # Similarity does not change operator composition.
        assert R**(-n)*forms[k]*R**n==L*R**(k+2*n)
        assert forms[k]*forms[n]==R**(n-k)
        assert forms[k]**2==eye(2)
assert not zero(Lp-L)
# Finite order countermodel: parity labels can collapse (rotation order 3).
Z=Matrix([[-F(1,2),-sqrt(3)/2],[sqrt(3)/2,-F(1,2)]])
assert zero(Z**3-eye(2)) and zero(L*Z**1-L*Z**4)
print('EXACT PASS: half pullback, signed reflection algebra, 41 distinct reflection operators, finite-order negative control')
