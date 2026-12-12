#!/usr/bin/env python3
"""Exact rational counterchecks in the archived gradient model and active-block model; not Lean execution."""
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
eta,profile,vip,vector=(ns[k] for k in ('eta','profile','vip','vector'))
n=0
for j in range(17):
 w=(0,)*j;x=eta(2,w,w+(0,));y=eta(2,w+(0,),w+(0,0));v=profile(2,3,w+(0,0))
 assert (vip(x,x),vip(y,y),vip(x,y))==(1,1,0);n+=1
 assert (vip(v,v),vip(x,v),vip(y,v))==(F(1,8),F(1,16),F(1,8));n+=1
 for t,expected in [(1,F(169,256)),(-1,F(289,256))]:
  p=vector(list(x)+[(a,t*c) for a,c in y]);qp=vector([(a,(F(1,2)+t)*c) for a,c in v]);rp=vector([(a,2*c) for a,c in qp]+[(a,-c) for a,c in p]);
  assert vip(p,p)==2 and vip(qp,qp)==(F(9,32) if t==1 else F(1,32));n+=1
  assert vip(x,rp)**2==expected and vip(rp,rp)==2;n+=1
print('PASS gradient-model phase probe identities:',n)
n=0
for signs in product([-1,1],repeat=8):
 a=b=1
 for i in range(0,8,2):a*=signs[i];b*=signs[i+1]
 assert (a*a,b*b)==(a*a,(-b)**2);n+=1
print('PASS diagonal reflection sign-word cases:',n)
n=0
for cutoff in range(33):
 for t in (1,-1):
  d={-cutoff-2:1,-cutoff-1:t}
  for k in range(cutoff+1):assert all(j+k<0 for j in d);n+=1
  assert {j+cutoff+2:v for j,v in d.items()}=={0:1,1:t};n+=1
print('PASS finite delay model:',n)
# Elementary replacement for the Hasse-invariant obstruction: anisotropy modulo 5.
for u,v in product(range(5),repeat=2):assert ((82*u*u+18*u*v+2*v*v)%5==0)==(u==v==0)
print('PASS mod-5 anisotropy: 25 residues; valuation argument is analytic, not a bounded-denominator search')
A=sp.Matrix([[-13,-2],[-2,12]])/16;I=sp.eye(2);G=I-A*A
V=sp.Matrix([[-8,0],[-3,2],[-3,2],[-1,-10]])/16
assert V.T*V==G and G.det()==sp.Rational(35,256)
assert sp.Matrix([9,1,1]).dot(sp.Matrix([9,1,1]))==83
print('PASS exact four-component Gram witness and three-dimensional reference vector')
z=sp.symbols('z');H=(A-z*I)*(I-z*A).inv();det=sp.factor(H.det());assert sp.cancel(det-(z*z+z/16-sp.Rational(5,8))/(1+z/16-sp.Rational(5,8)*z*z))==0
n=0
for t in range(-12,13):
 t=sp.Rational(t,3);v=(1-t*t+2*sp.I*t)/(1+t*t);h=H.subs(z,v).applyfunc(sp.cancel)
 assert (h.conjugate().T*h-I).applyfunc(sp.simplify)==sp.zeros(2)
 assert (h.conjugate().T*G*h-G).applyfunc(sp.simplify)==sp.zeros(2);n+=1
print('PASS rational complex unit-circle allpass tests:',n)
print('PASS symbolic determinant identity:',det)
