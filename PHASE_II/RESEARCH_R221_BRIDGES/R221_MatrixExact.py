#!/usr/bin/env python3
"""Exakte, vom Lean-Projekt unabhängige rationale/symbolische Gegenprüfungen.

Keine globale Trägeridentifikation, kein Lean-Kerneltest.
"""
import sympy as S
I=S.eye(2)
zero=S.zeros(2)
la=S.Rational(1,8)
root7=S.sqrt(7)
P=S.diag(1,0)
Q=S.Matrix([[la, root7/8],[root7/8,1-la]])
r=S.Rational(8)/root7
J=S.simplify(r*(P*Q-Q*P))
R=2*P-I
T=P*Q*P
assert P*P==P and Q*Q==Q and P.T==P and Q.T==Q
assert P*Q*P==la*P
assert J*J==-I
assert R*R==I
assert J*R==-R*J
assert J.T*J==I and R.T*R==I
assert T==S.diag(la,0)
assert S.simplify(T*J-J*T)!=zero
# Historienordnungen PQ und QP sind bereits auf dieser endlichen Ebene verschieden.
assert P*Q!=Q*P and (P*Q).T==Q*P
# Der gemeinsame Kommutant von J und der Menge symmetrischer reeller Matrizen
# ist eindimensional; eine komplex-lineare selbstadjungierte Mode kann
# hier keine zwei verschiedenen komplexen Eigenwerte besitzen.
a,b,c,d=S.symbols('a b c d', real=True)
A=S.Matrix([[a,b],[c,d]])
equations=list(A*J-J*A)+list(A-A.T)
sol=S.linsolve(equations,[a,b,c,d]);assert sol==S.FiniteSet((d,0,0,d)),sol
# Lorentz B13: positive definite real E plus fundamental symmetry S4.
E4=S.diag(S.Rational(5,4),1,1,1)
S4=S.diag(1,-1,-1,-1)
G4=E4*S4
assert G4==S.diag(S.Rational(5,4),-1,-1,-1)
assert G4.det()!=0
assert E4*S4==S4*E4
assert all(x>0 for x in E4.diagonal())
assert len([x for x in G4.eigenvals() if x>0])==1
# Abstrakter Response-V/D-Doppelraum mit konkret symmetrischem DtN D.
D=S.diag(2,3);Di=D.inv()
O=S.zeros(2)
Jdual=(O.row_join(-Di)).col_join(D.row_join(O))
Sdual=(O.row_join(Di)).col_join(D.row_join(O))
Id4=S.eye(4)
B=(D.row_join(O)).col_join(O.row_join(Di))
assert Jdual*Jdual==-Id4
assert Sdual*Sdual==Id4
assert Jdual*Sdual==-Sdual*Jdual
assert Jdual.T*B*Jdual==B
assert Sdual.T*B*Sdual==B
assert len(Sdual.nullspace())==0
assert Sdual.charpoly().as_expr().factor()==(S.Symbol('lambda')-1)**2*(S.Symbol('lambda')+1)**2
assert (B*Sdual).T==B*Sdual
assert sorted((x,float(x)) for x in (B*Sdual).eigenvals())==[(-1,-1.0),(1,1.0)]
assert B*Sdual!=G4
# B*Sdual hat neutrale Signatur (2,2), G4 (1,3). Congruence is impossible.
assert (B*Sdual).eigenvals() == {-1:2,1:2}
assert G4.eigenvals()=={S.Rational(5,4):1,-1:3}
# Nicht-Hermitesch-positiv: vorhandene komplex-bilineare G674-Form.
vec=(S.Integer(0),S.Integer(1))
real_bilinear=vec[0]*vec[0]-vec[1]*vec[1]
assert real_bilinear==-1
real_hermitian=vec[0]**2+vec[1]**2
assert real_hermitian==1
print('R221 EXACT-PASS: P55 rank-one projections, mode J, anti-linear split, real T spectrum')
print('R221 EXACT-PASS: selfadjoint J-commutant = scalar identity on a complex line')
print('R221 EXACT-PASS: dual V+D Clifford model, equal +/- multiplicities and neutral (2,2)')
print('R221 EXACT-PASS: local B13 Gram (1,3) != neutral (2,2); no congruence of these forms')
print('R221 EXACT-PASS: G674-style complex-bilinear B(ix,ix)=-1, corrected Hermitian H(ix,ix)=1')
print('STATUS: exact independent algebraic models; not yet Lean formalizations or actual CNNA carrier maps')
