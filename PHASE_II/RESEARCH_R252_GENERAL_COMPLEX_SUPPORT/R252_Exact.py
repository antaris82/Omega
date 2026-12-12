from fractions import Fraction as F
import sympy as S
from itertools import product
# Independent finite matrix test: P,Q with one nontrivial principal angle, arbitrary
# common and orthogonal summands. Not an independent derivation of the Haar model.
count=0
for p,q,k in product(range(2,7),range(3,10),range(1,5)):
    if p>=q: continue
    l=F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
    l=S.Rational(l.numerator,l.denominator)
    h=S.sqrt(l*(1-l))
    P=S.diag(1,0,1,1,0,0)
    Q=S.diag(S.Matrix([[l,-h],[-h,1-l]]),1,0,1,0)
    I=S.eye(6); A=P*Q*P; C=P*Q-Q*P; J=C/h
    U=S.eye(6)[:,0]; V=J*U; M=U*U.T+V*V.T; L=2*P-I; T=L*(2*Q-I)
    assert S.simplify(Q*Q-Q)==S.zeros(6)
    assert S.simplify(A*(A-I)*(A-l*I))==S.zeros(6)
    assert S.simplify(J*J+M)==S.zeros(6)
    assert S.simplify(C-h*J)==S.zeros(6)
    assert C.rank()==2
    assert S.simplify(J-(-U*V.T+V*U.T))==S.zeros(6)
    assert L*J+J*L==S.zeros(6)
    B=S.Matrix.hstack(U,V); E=B.T*B; G=B.T*L*B
    assert E==S.eye(2) and G==S.diag(1,-1)
    assert S.simplify(B.T*T*B-S.Matrix([[2*l-1,-2*h],[2*h,2*l-1]]))==S.zeros(2) # sign convention J=C/h
    H=S.Matrix([[S.Rational(5,3),S.Rational(4,3)],[S.Rational(4,3),S.Rational(5,3)]])
    assert H.T*G*H==G
    count+=1
# Counterexample: two nontrivial equal angles gives same cubic but rank 4.
Q0=S.Matrix([[S.Rational(1,4),S.sqrt(3)/4],[S.sqrt(3)/4,S.Rational(3,4)]])
P=S.diag(1,0,1,0);Q=S.diag(Q0,Q0); A=P*Q*P;I=S.eye(4)
assert A*(A-I)*(A-S.Rational(1,4)*I)==S.zeros(4)
assert (P*Q-Q*P).rank()==4
print('EXACT:',count,'finite principal-angle models; rank-four counterexample to cubic-only inference')
