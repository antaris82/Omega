#!/usr/bin/env python3
"""Exact comparison in the archived full-gradient model. No native kernel test."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from itertools import combinations
import sympy as sp
root=Path(__file__).resolve().parents[2]
legacy=root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py'
ns={'F':F,'lru_cache':lru_cache}
text=legacy.read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
exec(compile(text,str(legacy),'exec'),ns)
eta,profile,vip,vector,edge,cone,comm,cross=(ns[k] for k in ('eta','profile','vip','vector','edge','cone','complement_comm','cross_vectors'))
# Actual root evaluation Gram, profile Gram and skew-square test.
checks=0
for p in range(2,9):
 for q in range(p+1,12):
  l=F((p-1)*(q-p),p*p*(q-1));a=F(-1,p-1);b=-l*a/(1-l)
  for c,d in combinations(range(p),2):
   ec,ed=eta(p,(),(c,)),eta(p,(),(d,));xc,xd=profile(p,q,(c,)),profile(p,q,(d,))
   zc=vector(list(xc)+[(v,-l*w) for v,w in ec]);zd=vector(list(xd)+[(v,-l*w) for v,w in ed]);g=l*(1-l)
   assert vip(ec,ed)==a and vip(xc,xd)==0 and vip(ec,xd)==l*a
   assert vip(ec,zc)==vip(ec,zd)==vip(ed,zc)==vip(ed,zd)==0
   assert vip(zc,zd)==g*b and vip(zc,zc)==vip(zd,zd)==g
   def k(e,z,x):return vector([(v,w*vip(z,x)) for v,w in e]+[(v,-w*vip(e,x)) for v,w in z])
   s1=k(ec,zc,k(ed,zd,ec));s2=k(ed,zd,k(ec,zc,ec))
   assert vip(ec,vector(list(s1)+list(s2)))==-2*g*a*b!=0
   if p>2:
    assert g*(1+a)*(1+b)!=g*(1-a)*(1-b)
    assert g*(1+a)*(1-b)!=g*(1-a)*(1+b)
   checks+=1
print('PASS sibling crossing Gram, non-anticommutation and unequal sum/difference singular squares:',checks)
tri=0
for p in range(3,10):
 for c,d,e in combinations(range(p),3):
  x,y,z=(eta(p,(),(t,)) for t in (c,d,e))
  assert vip(x,y)*vip(y,z)*vip(z,x)==-F(1,(p-1)**3);tri+=1
print('PASS exact negative real Bargmann products:',tri)
# Actual complement pairs, no substitution by arbitrary skew operators.
# Group by shared profile target to recover <=2 wedges.
family=[]
for p in range(2,6):
 for u in [(),(0,),(1,)]:
  for c in range(min(p,3)):
   family.append((p,u,u+(c,)))
   family.append((p,u,u+(c,0)))
rank4=equal=0;example=None
for x,y in combinations(family,2):
 if x[0]==y[0]:continue
 terms=comm(x,y);groups={}
 for key,sign in terms:
  a,b=cross(key);groups.setdefault(b,[]).extend((v,sign*w) for v,w in a)
 pairs=[(vector(a),b) for b,a in groups.items() if vector(a)]
 assert len(pairs)<=2
 if len(pairs)!=2:continue
 vs=[v for ab in pairs for v in ab];G=sp.Matrix([[vip(a,b) for b in vs] for a in vs]);
 if G.det()==0:continue
 J=sp.diag(sp.Matrix([[0,1],[-1,0]]),sp.Matrix([[0,1],[-1,0]]));K=J*G;K2=K*K
 disc=sp.trace(K2*K2)-sp.trace(K2)**2/4
 assert disc>=0;rank4+=1;equal+=int(disc==0)
 if example is None:example=(x,y,str(-sp.trace(K2)/2),str(G.det()),str(disc))
print('Rank-four actual complement commutators:',rank4,'equal singular squares:',equal,'(finite sample only)')
print('Example (pair, sum of squared singular values, product, squared difference):',example)
# Shell Gram formula, exact finite sample of selected shells, no infinite spectral certification.
# eta shell r: Gram = p^(-(r-1)) times (delta - 1/p).
from itertools import product
shells=0
for p in range(2,7):
 for r in range(1,5):
  es=[eta(p,(),(c,)) for c in range(p)]
  ws=list(product(range(p),repeat=r))
  mats=[[vip(e,vector([(edge(w),F(1))])) for w in ws] for e in es]
  for c in range(p):
   for d in range(p):
    assert sum(a*b for a,b in zip(mats[c],mats[d]))==F(1,p**(r-1))*(F(c==d)-F(1,p));shells+=1
print('PASS exact ancestor evaluation shell Gram:',shells)
for L in range(3,11):
 # finite cutoff upper bound, infinite bound justified separately by telescoping comparison
 for cap in (8,32,128):
  S=sum((F(1,p**L) for p in range(2,cap+1)),F(0))
  D=sum((F(p-1,p**L) for p in range(2,cap+1)),F(0))
  assert 8*(S+4*D)<=40*F(1,2**(L-3))
print('PASS rational finite shell bounds: 24')
