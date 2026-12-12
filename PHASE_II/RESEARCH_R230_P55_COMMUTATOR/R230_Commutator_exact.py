import sympy as s
I=s.eye(6)
Z=s.zeros(6)
B=[I[:,i] for i in range(6)]

def eq(A,B):
    return (A-B).applyfunc(s.simplify)==s.zeros(*A.shape)

def proj(*vs):
    X=s.Matrix.hstack(*vs)
    return (X*(X.T*X).inv()*X.T).applyfunc(s.simplify)

# Projection matrices constructed from generating columns, not from the proposed J formula.
# Mix all coordinates by an exact rational orthogonal transformation.
h=s.Matrix([1,2,3,4,5,6]); R=I-2*h*h.T/(h.T*h)[0]
assert eq(R.T*R,I)
P=proj(R*B[0],R*B[2],R*B[3]);Q=proj(R*(B[0]+s.sqrt(7)*B[1]),R*B[2],R*B[4])
assert eq(P*P,P) and eq(Q*Q,Q) and eq(P.T,P) and eq(Q.T,Q)
A=P*Q*P; l=s.Rational(1,8)
assert eq(A*(A-I)*(A-l*I),Z)
Em=(A-A*A)/(l*(1-l));assert Em.rank()==1
C=P*Q-Q*P; J=(C/s.sqrt(l*(1-l))).applyfunc(s.simplify)
W=3*R*B[0]; V=J*W; e=(W.T*W)[0]; assert e==9
S=(W*W.T+V*V.T)/e
assert eq(Em,W*W.T/e)
assert eq(J,(V*W.T-W*V.T)/e)
assert C.rank()==2 and J.rank()==2 and S.rank()==2
assert eq(J.T,-J) and eq(J*J,-S) and eq(J**3,-J)
assert eq(S*S,S) and eq(S.T,S) and eq(S*P,P*S) and eq(S*Q,Q*S)
assert eq(C*(I-S),Z)
# Existing rotation-polynomial convention G657 on reversed frame (V,W).
# Direct two-plane action and polynomial agree; use non-unit W,V to test the energy denominator.
def rot(a,b): return I+(a-1)*S-b*J
for a,b in [(s.Rational(3,5),s.Rational(4,5)),(s.Rational(5,13),s.Rational(12,13))]:
    T=rot(a,b)
    assert eq(T.T*T,I) and eq(T*J,J*T)
    assert eq(T*W,a*W-b*V) and eq(T*V,b*W+a*V)
    assert eq(T*(I-S),I-S)
a,b,c,d=map(s.Rational,['3/5','4/5','5/13','12/13'])
assert eq(rot(a,b)*rot(c,d),rot(a*c-b*d,a*d+b*c))
# Extended spectral projectors on the full complexification (not on the real carrier).
E0=I-S;Ep=(S-s.I*J)/2;En=(S+s.I*J)/2
for E in [E0,Ep,En]: assert eq(E*E,E) and eq(E.conjugate().T,E)
assert eq(Ep*En,Z) and eq(E0*Ep,Z) and eq(E0*En,Z)
assert eq(E0+Ep+En,I) and eq(s.I*Ep-s.I*En,J)
# The uncorrected full-space (I-iJ)/2 is not idempotent.
wrong=(I-s.I*J)/2;assert not eq(wrong*wrong,wrong)
# Counterexample: same cubic polynomial but two middle eigenvectors -> rank four commutator.
P2=proj(B[0],B[2],B[4]);Q2=proj(B[0]+s.sqrt(7)*B[1],B[2]+s.sqrt(7)*B[3],B[4])
A2=P2*Q2*P2
assert eq(A2*(A2-I)*(A2-l*I),Z)
assert ((A2-A2*A2)/(l*(1-l))).rank()==2 and (P2*Q2-Q2*P2).rank()==4
print('EXACT PASS: rank-two formula, support and reducing subspace, G657 rotation signs/group, full-space complex projectors, two negative controls; finite model only')
