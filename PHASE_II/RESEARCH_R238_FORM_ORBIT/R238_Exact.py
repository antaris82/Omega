from sympy import Matrix, eye, sqrt, simplify, expand, Rational, zeros
from fractions import Fraction as F
L=Matrix([[1,0],[0,-1]])
J=Matrix([[0,-1],[1,0]])
P=(eye(2)+L)/2
Q=Matrix([[1,-sqrt(7)],[-sqrt(7),7]])/8
Lp=2*Q-eye(2)
T=L*Lp
H=(eye(2)+sqrt(7)*J)/sqrt(8)
K=J*L
W=Matrix([1,0]); V=J*W
assert T.T*T==eye(2)
assert simplify(T.T*L*T-Lp*L*Lp)==zeros(2)
assert simplify(H*H-T)==zeros(2)
assert simplify(H*Q-P*H)==zeros(2)
assert simplify(H*Q*H.T-P)==zeros(2)
assert simplify(H*Lp*H.T-L)==zeros(2)
assert simplify(T*L-L*T.T)==zeros(2)
assert K*K==eye(2)
# Exact independent rational representation of c+i sqrt(7) d.
def mul(z,w):
    a,b=z;c,d=w
    return a*c-7*b*d,a*d+b*c
p=(F(1),F(0)); z=(F(-3,4),F(1,4)); seen=set()
for n in range(101):
    a,b=p
    assert a*a+7*b*b==1
    form=(a*a-7*b*b,-2*a*b)
    assert form not in seen
    seen.add(form)
    if n: assert form[0]!=1
    p=mul(p,z)
# A rotation of finite order four is a counterexample to automatic form-orbit injectivity.
assert J.T*L*J==-L and (J*J).T*L*(J*J)==L and J*J != eye(2)
print('EXACT: half-step intertwining, conjugate forms, 101 distinct form coefficients; order-four counterexample')
