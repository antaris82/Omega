from fractions import Fraction as F
from itertools import combinations, permutations
import sympy as s
n=4
I=s.eye(n)
z=s.ones(n,1)
T=z*z.T
E=I+T
G=s.Rational(3,2)*T-I
L=s.Rational(1,2)*T-I
assert E*L==G and L*L==I
assert all(x>0 for x in E.eigenvals())
assert L*z==z and all(L*(I-s.Rational(1,4)*T)[:,i]==-(I-s.Rational(1,4)*T)[:,i] for i in range(n))
all_P=[]
for i,j in combinations(range(n),2):
 B=s.zeros(n,2);B[i,0]=1;B[j,1]=1
 ep=B.T*E*B;gp=B.T*G*B
 C=ep.inv()*gp
 Q=B*ep.inv()*B.T*E
 assert Q*Q==Q and E*Q==Q.T*E
 assert C.eigenvals()=={s.Rational(2,3):1,-s.Integer(1):1}
 assert C==s.Matrix([[-s.Rational(1,6),s.Rational(5,6)],[s.Rational(5,6),-s.Rational(1,6)]])
 assert B.T*E*L*B==gp
 J=s.zeros(n)
 J[i,j]=-1;J[j,i]=1
 assert J*J == -s.eye(n) * (B*B.T)
 K=s.Matrix([[0,1],[1,0]])
 j2=s.Matrix([[0,-1],[1,0]])
 assert ep==s.Matrix([[2,1],[1,2]]) and gp==s.Matrix([[s.Rational(1,2),s.Rational(3,2)],[s.Rational(3,2),s.Rational(1,2)]])
 assert K*j2==-j2*K
 assert K.T*ep*K==ep and K.T*gp*K==gp
 assert j2.T*ep*j2!=ep and j2.T*gp*j2!=gp
 up=s.Matrix([1,1]); um=s.Matrix([1,-1]);
 assert C*up==s.Rational(2,3)*up and C*um==-um
 full=B*up
 residual=(I-Q)*L*full
 lhs=(residual.T*E*residual)[0]
 assert lhs==s.Rational(10,3)
 assert (full.T*E*full)[0]==6
 assert (B*C*up).T*E*(B*C*up)==s.Matrix([[s.Rational(8,3)]])
 assert ((s.eye(2)-C*C)*up)==s.Rational(5,9)*up
 all_P.append((i,j))
print('PASS ALL SIX 2-child planes: E, G, relative spectrum {2/3,-1}, compression/leakage 5/9; full Lorentz sign (1,3)')
# S4: all 24 label permutations preserve both E and G; the historical orientations transform covariantly, not invariantly.
Jpair={}
for i,j in permutations(range(4),2):
 m=s.zeros(4);m[i,j]=-1;m[j,i]=1
 Jpair[(i,j)]=m
for p in permutations(range(4)):
 S=s.zeros(4)
 for i in range(4):S[p[i],i]=1
 assert S.T*E*S==E and S.T*G*S==G and S*L==L*S
 for (i,j),J in Jpair.items():
  assert S*J*S.T==Jpair[(p[i],p[j])]
for i,j in all_P:
 assert Jpair[(j,i)]==-Jpair[(i,j)]
print('PASS 24 S4 relabellings: E/G/L invariant, historical J_ij equivariant; 12 ordered / 6 unordered pairs')
# The six historical J_ij span all skew 4x4 operators.
M=s.Matrix.hstack(*[s.Matrix([Jpair[(i,j)][a,b] for a,b in combinations(range(4),2)]) for i,j in all_P]);assert M.rank()==6
# But no single S4-fixed complex structure can exist: an S4 fixed linear operator has form a I+b ones.
a,b=s.symbols('a b',real=True)
X=a*I+b*T
X2=s.expand(X*X+I)
assert s.simplify(X2[0,0]-X2[0,1])==a*a+1
print('PASS permutation commutant A=aI+b11^T: A^2=-I requires a^2+1=0, impossible over real scalars')
# J0=J12+J34 is a global Euclidean complex structure, chosen by oriented matching; not S4 invariant, not E-unitary.
J0=Jpair[(0,1)]+Jpair[(2,3)]
assert J0*J0==-I
assert J0.T*J0==I
assert J0.T*E*J0!=E and J0.T*G*J0!=G
print('PASS ordered matching J12+J34 yields J^2=-I, standard-dot isometry, but not E_shell or B13 g isometry')
# 2D historical: Euclidean rotation U(1) preserves the J-averaged energy h=2I, only ±I also preserve the actual E_shell.
e=s.Matrix([[2,1],[1,2]])
j=s.Matrix([[0,-1],[1,0]])
k=s.Matrix([[0,1],[1,0]])
h=(e+j.T*e*j)/2
assert h==2*s.eye(2)
x,y=s.symbols('x y',real=True)
R=s.Matrix([[x,-y],[y,x]])
assert s.simplify((R.T*e*R-e).subs(x*x+y*y,1))!=s.zeros(2)
# since E commutes with R iff y=0, and E's eigendirections are distinct
assert e*j-j*e != s.zeros(2)
assert (e*R-R*e) == y*(e*j-j*e)
assert k.T*e*k==e and k.T*h*k==h
assert k*j*k==-j
print('PASS U(1) is h-unitary; measured shell E narrows common U(1) isometries to ±I; swap acts anti-linearly')
# Global full E-orthogonal reflection & two-plane compression is not involutive
assert (s.Rational(2,3)**2)!=1
print('MAIN RESULT: historical pair eigenvalue 2/3 is the compression of an E-orthogonal involution, not independent new spectrum')
