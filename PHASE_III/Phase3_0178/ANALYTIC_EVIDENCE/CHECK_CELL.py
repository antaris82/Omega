#!/usr/bin/env python3
"""Exact scalar tests in the archived compatible gradient model; not Lean execution."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from itertools import product
import sympy as sp
root=Path(__file__).resolve().parents[2]
legacy=root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py'
ns={'F':F,'lru_cache':lru_cache}
text=legacy.read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
exec(compile(text,str(legacy),'exec'),ns)
eta,profile,vip,vector,edge,cone,comm,cross=(ns[k] for k in ('eta','profile','vip','vector','edge','cone','complement_comm','cross_vectors'))
# Actual pair E=D2(root,0), F=D3(1,10). In the binary sector the two eta vectors
# have orthonormal coordinates (1,0) and (1/2,1); the common meet difference is diag(0,1).
e=eta(2,(),(1,));f=eta(2,(),(1,0));h=vector(list(f)+[(a,-F(1,2)*c) for a,c in e]); basis=[e,h]
assert [[vip(x,y) for y in basis] for x in basis]==[[1,0],[0,1]]
assert h==eta(2,(1,),(1,0))
u=sp.Matrix([vip(e,x) for x in basis]);v=sp.Matrix([vip(f,x) for x in basis])
z=sp.Matrix([0,1]);lam=vip(profile(2,3,(1,)),profile(2,3,(1,)))
assert lam==F(1,8) and vip(profile(2,3,(1,0)),profile(2,3,(1,0)))==lam
M=z*z.T+lam*(u*u.T-v*v.T)
assert M==sp.Matrix([[sp.Rational(3,32),-sp.Rational(1,16)],[-sp.Rational(1,16),sp.Rational(7,8)]])
I=sp.eye(2);A=2*M-I;D=I-A*A;G=M*(I-M)
assert G.trace()==sp.Rational(191,1024) and G.det()==sp.Rational(35,4096)
assert G.trace()**2-4*G.det()==sp.Rational(641,1048576)
# Cross-check the archived four-wedge scalar derivation, independently of this compression.
terms=comm((2,(),(0,)),(3,(1,),(1,0)));groups={}
for key,sign in terms:
 a,b=cross(key);groups.setdefault(b,[]).extend((v,sign*w) for v,w in a)
vs=[v for a,b in groups.items() for v in (vector(b),a)]
Gram=sp.Matrix([[vip(a,b) for b in vs] for a in vs]);K=sp.diag(sp.Matrix([[0,1],[-1,0]]),sp.Matrix([[0,1],[-1,0]]))*Gram
assert Gram.det()==G.det() and -sp.trace(K*K)/2==G.trace() and Gram.det()>0
print('PASS archived actual pair: orthonormal regional coordinates, compression, independent wedge invariant')
print('M=',M,' A=',A,' C*C=',D)
print('eigenvalues M:', M.eigenvals(),'eigenvalues A:', A.eigenvals())
# Direct rational Gram match, no eigenvectors or sqrt in the outlet.
V=sp.Matrix([[9,0],[1,-2],[1,0],[0,10],[0,2]])/16
assert V.T*V==D and V.rank()==2
# Search for a four-dimensional integer Gram witness (not assumed to be minimal).
def vecs(n,d):
 if d==0:
  if n==0:yield ()
  return
 from math import isqrt
 for k in range(-isqrt(n),isqrt(n)+1):
  for y in vecs(n-k*k,d-1):yield (k,)+y
best=None
for d in range(2,5):
 aa=list(vecs(83,d));bb=list(vecs(108,d));hit=next(((x,y) for x in aa for y in bb if sum(i*j for i,j in zip(x,y))==-2),None)
 print('integer /16 Gram search dimension',d,'solutions of separate norms',len(aa),len(bb),'match',hit)
 if hit is not None:
  best=sp.Matrix(hit).T/16;assert best.T*best==D;break
if best is not None: V=best
print('PASS rational outlet Gram; V=',V)
# For a return-free outlet with isometric disjoint block shifts, the total history Gram telescopes.
count=0
for n in range(1,25):
 W=sp.Matrix.vstack(*[V*A**k for k in range(n)])
 assert W.rank()==2 and W.T*W==I-A**(2*n);count+=1
 assert (I-A**(2*n)).det()>0;count+=1
print('PASS exact history rank and telescoping energy:',count)
# Full two-projection observability identity with rational orthogonal projectors.
import random
rng=random.Random(178);count=0
for d in range(2,8):
 for trial in range(12):
  r=rng.randrange(1,d);E=sp.diag(*([1]*r+[0]*(d-r)))
  B=sp.Matrix([[rng.randrange(-3,4) for _ in range(2)] for _ in range(d)])
  if B.rank()!=B.cols:continue
  Q=B*(B.T*B).inv()*B.T;I0=sp.eye(d);U=(2*E-I0)*(2*Q-I0);Ac=E*U*E;C=(I0-E)*U*E;Dc=(I0-E)*U*(I0-E)
  assert C*Ac==Dc*C and C.T*C==E-Ac*Ac and (E*Q-Q*E).rank()==2*C.rank();count+=1
  for n in (1,2,4):assert sp.Matrix.vstack(*[C*Ac**k for k in range(n)]).rank()==C.rank();count+=1
print('PASS exact two-projection identities/ranks:',count)
# Echo transfer function: h0=c, hn=-(1-c^2)c^(n-1), n>=1.
count=0
for c in [F(-3,4),F(-1,2),F(0),F(1,3),F(4,5)]:
 q=1-c*c
 for n in range(1,31):
  es=c*c+sum((q*q*c**(2*j) for j in range(n-1)),F(0));assert es+q*c**(2*(n-1))==1;count+=1
  # Direct finite autocorrelation plus closed geometric tail.
  def h(k): return c if k==0 else -q*c**(k-1)
  m=13
  partial=sum((h(k)*h(k+n) for k in range(m+1)),F(0))
  tail=q*c**(2*m+n)
  assert partial+tail==0;count+=1
print('PASS echo energy balance and geometric autocorrelation:',count)
# Independent finite Dirichlet model, exact rational scalar inner products at each truncation.
import runpy
solver=runpy.run_path(str(root.parent/'PHASE_II/RESEARCH_R228_P55_CLASSIFICATION/R228_IndependentDirichlet.py'))['project']
def atomval(a,w):
 t,u,p=a
 if t==0:return F(w==u)
 return F(1,p**(len(w)-len(u))) if len(w)>len(u) and ns['reachable'](u,w,p) else F(0)
def value(x,w):return sum((sum((c*atomval(a,w[:j]) for a,c in x),F(0)) for j in range(1,len(w)+1)),F(0))
errors=[]
for L in range(3,7):
 # On ternary descendants; these are all edges on which the two Q projections can be nonconstant.
 edges=[w for k in range(1,L+1) for w in product(range(3),repeat=k)]
 def q(x):
  top=solver(3,L-1,(1,),lambda w:value(x,w));sub=solver(3,L-2,(1,0),lambda w:value(x,w));return lambda w:top(w)-sub(w)
 Qs=[q(x) for x in basis];M_L=sp.Matrix([[sum(((value(x,w)-value(x,w[:-1]))*(y(w)-y(w[:-1])) for w in edges),F(0)) for y in Qs] for x in basis]);err=max(abs(t) for t in M_L-M);errors.append(err)
 print('finite independent depth',L,'M=',M_L,'max error=',float(err))
assert all(b<a for a,b in zip(errors,errors[1:]));print('PASS decreasing finite Dirichlet comparison (not proof of the limit)')
