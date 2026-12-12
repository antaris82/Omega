"""Independent exact real/complex coordinate check; DOES NOT establish Lean theorems."""
import sympy as S
h=S.Rational(1,2)
I=S.I
J=S.Matrix([[0,-1],[1,0]])
Jc=S.diag(J,J)
Z=S.zeros(2); ident=S.eye(2)
Iext=S.BlockMatrix([[Z,-ident],[ident,Z]]).as_explicit()
Pplus=(S.eye(4)-Iext*Jc)/2
Pminus=(S.eye(4)+Iext*Jc)/2
assert Jc*Jc==-S.eye(4)
assert Iext*Iext==-S.eye(4)
assert Iext*Jc==Jc*Iext
assert Pplus*Pplus==Pplus
assert Pminus*Pminus==Pminus
assert Pplus*Pminus==S.zeros(4)
assert Pplus+Pminus==S.eye(4)
assert Jc*Pplus==Iext*Pplus
assert Jc*Pminus==-Iext*Pminus
assert Pplus.rank()==Pminus.rank()==2
vplus=S.Matrix([1,0,0,-1]);vminus=S.Matrix([1,0,0,1]);
assert Pplus*vplus==vplus and Pminus*vplus==S.zeros(4,1)
assert Pminus*vminus==vminus and Pplus*vminus==S.zeros(4,1)
assert Jc*vplus==Iext*vplus and Jc*vminus==-Iext*vminus
x,y,s,t=S.symbols('x y s t',real=True)
c=S.Matrix([x,y,s,t]);cp=Pplus*c;cm=Pminus*c
assert cp==S.Matrix([h*(x-t),h*(y+s),h*(s+y),h*(t-x)])
assert cm==S.Matrix([h*(x+t),h*(y-s),h*(s-y),h*(t+x)])
# Existing Run2B05.externalHermitian is conjugate-linear in first slot.
# H(X,Y)=E(U)*(x.conj_real.x + i * wedge), where the real P55 frame is orthogonal
# with both squared norms equal to E(U).
C=S.Matrix([[1,0,I,0],[0,1,0,I]]) # [real xy,imag st] -> complex xy
assert S.simplify(C.conjugate().T*C - (S.eye(4)-I*Iext))==S.zeros(4)
# For any real coefficient vectors p,q the Hermitian is p^T Hmat q.
Hmat=C.conjugate().T*C
assert S.simplify(Pplus.T*Hmat-Hmat*Pplus)==S.zeros(4)
assert S.simplify(Pminus.T*Hmat-Hmat*Pminus)==S.zeros(4)
assert S.simplify(Pplus.T*Hmat*Pminus)==S.zeros(4)
assert S.simplify(vplus.T*Hmat*vminus)==S.zeros(1,1)
assert S.simplify(vplus.T*Hmat*vplus)==S.Matrix([[2]])
assert S.simplify(vminus.T*Hmat*vminus)==S.Matrix([[2]])
print('EXACT PASS: P± hermitian-orthogonal idempotents, complex rank 1 each, eigenvalues +/-i, E(U)-weighted Gram, no global J squared assumed')
