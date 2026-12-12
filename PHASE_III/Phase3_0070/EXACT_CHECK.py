"""Finite exact crosschecks; not an infinite limit or a Lean kernel test."""
import itertools, random
import sympy as s
from fractions import Fraction as F
count=0
def check(x):
 global count
 assert x
 count+=1
# Tail shift conjugation: every adjacent edge has absolute weight 1. Real sign recursion saturates inner entries.
for pairs in range(2,7):
 for sig in itertools.product((-1,1), repeat=pairs):
  n=2*pairs; J=s.zeros(n); T=s.zeros(n)
  for i in range(n-1):T[i+1,i]=1
  for i,a in enumerate(sig): J[2*i+1,2*i]=a; J[2*i,2*i+1]=-a
  A=T.T*J*T-J
  check(A.T==-A)
  check(all(abs(A[i+1,i])==1 for i in range(n-1)))
  x=[1,1]
  for i in range(1,n-1):x.append(int(A[i,i-1]*A[i,i+1])*x[i-1])
  y=A*s.Matrix(x)
  check(all(abs(y[i])==2 for i in range(1,n-1)))
  check(y.dot(y)>=4*(n-2))
  # check exact tail stationarity for Wick monomials away from both truncation boundaries
  for a,c in [(0,0),(1,0),(0,1),(1,1),(2,0),(0,2)]:
   P=T**a*T.T**c
   for j in range(c,max(c,n-a-1)):
    check((T.T*P*T-P)[:,j]==s.zeros(n,1))
# Actual Green from grounded tree path intersections, symmetric regularized rank one.
rng=random.Random(700)
for n in range(3,9):
 for case in range(5):
  parent=[None]+[rng.randrange(i) for i in range(1,n)]
  paths=[set()]
  for i in range(1,n):paths.append(paths[parent[i]]|{i})
  xs=list(range(1,n-1)); r=n-1
  M=s.Matrix([[len(paths[i]&paths[j]) for j in xs] for i in xs]);u=s.Matrix([len(paths[i]&paths[r]) for i in xs]);d=s.Rational(1,len(paths[r]));N=M-d*u*u.T
  check(M-N==d*u*u.T)
  check(M.is_positive_definite and N.is_positive_definite)
  for z in [s.Rational(0),s.Rational(1,3),s.Rational(2)]:
   I=s.eye(len(xs)); L=(I+z*M).inv();R=(I+z*N).inv();v=R*u;c=1+z*d*(u.T*v)[0];e=d/c
   check(c>0 and e>0);check(R==R.T);check(v==c*L*u)
   A=L*M;B=N*R;check(A-B==e*v*v.T)
   for k in range(1,5):check(s.trace(A**k)-s.trace(B**k)==e*sum((v.T*B**j*A**(k-1-j)*v)[0] for j in range(k)))
# Rational harmonic-mode truncations: use squared norm in orthogonal Wold coordinates, avoid roots.
for b in range(2,10):
 for n in range(1,18):
  r2=F(1,b); weights=[(1-r2)*r2**j for j in range(n)]
  check(sum(weights)==1-r2**n)
  check(all(weights[i+1]==r2*weights[i] for i in range(n-1)))
  # unnormalized coordinates in actual descendants: b^j children times b^{-2j}
  check(sum(F(b**j,b**(2*j)) for j in range(n))==F(1-r2**n,1-r2))
for k in range(40):check(F(1,2**(2*k+2))==F(1,2**(k+1))**2)
print('PASS',count,'exact finite assertions (Toeplitz witnesses, regularized Green, harmonic norm tails, dyadic scale)')
