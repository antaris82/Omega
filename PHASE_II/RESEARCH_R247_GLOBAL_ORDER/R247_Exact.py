from fractions import Fraction as F
from itertools import product
from sympy import Matrix, eye, zeros, diag, Rational, sqrt, simplify, symbols, expand
# Independent finite-dimensional checks of the algebra, not a test of the actual global carrier.
I=eye(2); P=diag(1,0); Q=Matrix([[1,-sqrt(3)],[-sqrt(3),3]])/4
T=(2*P-I)*(2*Q-I); A=P*Q*P
assert simplify(A*(A-I)*(A-I/4))==zeros(2)
assert simplify(T**3)==I and T!=I and simplify(T**2)!=I
# Same cubic but different exact order. Endpoint witnesses matter.
P=diag(P,Matrix([[1]]),Matrix([[1]]),Matrix([[0]])); Q=diag(Q,Matrix([[0]]),Matrix([[1]]),Matrix([[0]])); I=eye(5)
A=P*Q*P; T=(2*P-I)*(2*Q-I)
assert simplify(A*(A-I)*(A-I/4))==zeros(5)
assert simplify(T**6)==I and all(simplify(T**j)!=I for j in range(1,6))
assert T[2,2]==-1
# Orthogonal conjugacy preserves result including non-coordinate projections.
V=Matrix([1,2,3,4,5]); S=I-2*V*V.T/(V.T*V)[0]
assert simplify(S.T*S)==I
P1=S*P*S.T;Q1=S*Q*S.T;T1=(2*P1-I)*(2*Q1-I);A1=P1*Q1*P1
assert simplify(A1*(A1-I)*(A1-I/4))==zeros(5)
assert simplify(T1**6)==I and all(simplify(T1**j)!=I for j in range(1,6))
# Generic Lagrange coefficients from the existing R229 scheme.
x,l,n=symbols('x l n'); E0=1-(1+l)*n*(1-l)*x+n*(1-l)*x*x; Em=n*x-n*x*x; E1=-n*l*l*x+n*l*x*x
assert expand(E0+Em+E1-1)==0
from sympy import rem
for e,ev in [(E0,0),(Em,l),(E1,1)]:
    assert simplify(rem((x-ev)*e.subs(n,1/(l*(1-l))),x*(x-1)*(x-l),x))==0
# Verify explicit independent pivot kernel directions, with arbitrary signed paths.
count=0
for k in range(1,8):
    for signs in product([-1,1],repeat=k):
        s=[F(sgn,2**(k-i-1)) for i,sgn in enumerate(signs)]; norm=sum(v*v for v in s)
        assert norm==F(4,3)*(1-F(1,4**k))
        assert s[-1] in (-1,1)
        for q in range(3,10):
            l1=F(q-2,4*(q-1)); B=[[l1*a*b for b in s] for a in s]
            assert sum(B[i][i] for i in range(k))==F(q-2,3*(q-1))*(1-F(1,4**k))
            for i in range(k-1):
                v=[F(0)]*k;v[i]=s[-1];v[-1]=-s[i]
                assert all(sum(B[j][t]*v[t] for t in range(k))==0 for j in range(k))
                # nonzero pivot on its own unique coordinate, zero at all other nonterminal coordinates
                assert all(v[j]==(s[-1] if j==i else 0) for j in range(k-1))
            count+=1
print('EXACT: three projection models (two with order 6 and one with order 3), Lagrange identities,',count,'signed ancestor matrices with kernel directions')
