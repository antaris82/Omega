import sympy as s
I=s.eye(5); h=s.Matrix([1,2,3,4,5]); R=I-2*h*h.T/(h.T*h)[0]
w=R[:,0]; v=R[:,1]; B=s.Matrix.hstack(w,v)
S=B*B.T; J=v*w.T-w*v.T
# Compute the R226 coordinate operation on all complex vectors through R230's support coordinates.
# Separate real/imaginary coordinate functions, not a preassigned global spectral matrix.
x=s.Matrix(s.symbols('x:5',real=True)); y=s.Matrix(s.symbols('y:5',real=True))
a,b=B.T*x; c,d=B.T*y
plus=B*s.Matrix([(a-d)/2,(b+c)/2])+s.I*B*s.Matrix([(c+b)/2,(d-a)/2])
minus=B*s.Matrix([(a+d)/2,(b-c)/2])+s.I*B*s.Matrix([(c-b)/2,(d+a)/2])
zero=(I-S)*(x+s.I*y)
Z=x+s.I*y
simpl=lambda m:m.applyfunc(s.simplify)
assert simpl(plus-(S-s.I*J)*Z/2)==s.zeros(5,1)
assert simpl(minus-(S+s.I*J)*Z/2)==s.zeros(5,1)
assert simpl(plus-(a-d+s.I*(b+c))/2*(w-s.I*v))==s.zeros(5,1)
# Coefficient for minus line is a+d + i(c-b), divided by two.
assert simpl(minus-(a+d+s.I*(c-b))/2*(w+s.I*v))==s.zeros(5,1)
assert simpl(zero+plus+minus-Z)==s.zeros(5,1)
assert simpl(J*plus-s.I*plus)==s.zeros(5,1)
assert simpl(J*minus+s.I*minus)==s.zeros(5,1)
assert simpl(J*zero)==s.zeros(5,1)
E=[I-S,(S-s.I*J)/2,(S+s.I*J)/2]
for i,A in enumerate(E):
    assert simpl(A*A-A)==s.zeros(5)
    assert simpl(A.conjugate().T-A)==s.zeros(5)
    for j,C in enumerate(E):
        if i!=j: assert simpl(A*C)==s.zeros(5)
assert [A.rank() for A in E]==[3,1,1]
assert simpl(((I-s.I*J)/2)**2-(I-s.I*J)/2)!=s.zeros(5)
print('EXACT PASS: coordinate lift, spectral lines, 3 Hermitian projections, reconstruction, nonzero null sector, incorrect identity-based projector rejected; finite model only')
# Separate follow-up model: the actual ordered product (2P-I)(2Q-I), not a free rotation.
P=w*w.T+R[:,2]*R[:,2].T+R[:,3]*R[:,3].T
q=w-s.sqrt(7)*v; Q=q*q.T/8+R[:,2]*R[:,2].T+R[:,4]*R[:,4].T
P=simpl(P); Q=simpl(Q)
T=simpl((2*P-I)*(2*Q-I))
assert simpl(P*Q-Q*P-s.sqrt(7)*J/8)==s.zeros(5)
assert simpl(T*S-(-s.Rational(3,4)*S+s.sqrt(7)*J/4))==s.zeros(5)
T2=simpl(T*T)
assert simpl(simpl(T2-I)*simpl(T2+s.Rational(3,2)*T+I))==s.zeros(5)
assert simpl(T*(w-s.I*v)-(-3+s.I*s.sqrt(7))/4*(w-s.I*v))==s.zeros(5,1)
assert simpl(T*(w+s.I*v)-(-3-s.I*s.sqrt(7))/4*(w+s.I*v))==s.zeros(5,1)
assert simpl(T*R[:,2]-R[:,2])==s.zeros(5,1)
assert simpl(T*R[:,3]+R[:,3])==s.zeros(5,1)
print('EXACT PASS: ordered reflection-product model, four distinct eigenvalues; follow-up, not new Lean theorem')
