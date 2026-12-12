"""Independent exact 2D/4D test. This is NOT a Lean kernel test.
The real P55 complex structure on coordinates (U, JU) and its external
complexification on the pair of real P55 planes.
"""
import sympy as s
I=s.I
J=s.Matrix([[0,-1],[1,0]])
Id=s.eye(2)
assert J*J==-Id
assert J.T*J==Id
Pp=(Id-I*J)/2
Pm=(Id+I*J)/2
assert s.simplify(Pp*Pp-Pp)==s.zeros(2)
assert s.simplify(Pm*Pm-Pm)==s.zeros(2)
assert s.simplify(Pp+Pm-Id)==s.zeros(2)
assert s.simplify(Pp*Pm)==s.zeros(2)
assert s.simplify(Pp.conjugate().T-Pp)==s.zeros(2)
assert s.simplify(Pm.conjugate().T-Pm)==s.zeros(2)
u=s.Matrix([1,0]);ju=J*u
zp=u-I*ju;zm=u+I*ju
assert J*zp==I*zp and J*zm==-I*zm
assert Pp*zp==zp and Pm*zm==zm
assert Pp*zm==s.zeros(2,1) and Pm*zp==s.zeros(2,1)
assert zp.conjugate().T*zm==s.zeros(1,1)
assert zp!=s.zeros(2,1) and zm!=s.zeros(2,1)
# Real 4x4 version, complexification H_real^2; Jc=diag(J,J), i_ext (a,b)=(-b,a)
Zero=s.zeros(2); Jc=s.diag(J,J)
Iext=s.BlockMatrix([[Zero,-Id],[Id,Zero]]).as_explicit()
assert Jc*Iext==Iext*Jc
assert Jc*Jc==-s.eye(4)
# Convert complex vector into pair of real coordinate vectors.
vplus=s.Matrix([1,0,0,-1]);vminus=s.Matrix([1,0,0,1]);
assert Jc*vplus==Iext*vplus
assert Jc*vminus==-Iext*vminus
assert vplus.T*vminus==s.zeros(1,1)
print('EXACT PASS: J plane isometry, Hermitian spectral idempotents, eigenvectors ±i, 4D real external pair')
