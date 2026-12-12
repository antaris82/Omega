#!/usr/bin/env python3
"""Exact regression checks, not a proof of an infinite Hilbert theorem."""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import random
root=Path(__file__).resolve().parents[2]
ns={'F':F,'lru_cache':lru_cache}
legacy=root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py'
source=legacy.read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
exec(compile(source,str(legacy),'exec'),ns)
edge,cone,eta,vector,vip=(ns[k] for k in ('edge','cone','eta','vector','vip'))
# Full-tail formulas restricted to an arbitrary input layer: actual wedge energies.
def wedge(f,g,x):
 return vector([(v,w*vip(g,x)) for v,w in f]+[(v,-w*vip(f,x)) for v,w in g])
def add(a,b,sgn=1):return vector(list(a)+[(v,sgn*w) for v,w in b])
rng=random.Random(165)
checks=0
for r in (4,5,6):
 for cap in (4,6,8):
  # Includes arbitrary superpositions across two disjoint parent cones, and labels outside the cap.
  for trial in range(3):
   roots=((0,),(1,)); x=vector([(edge(u+tuple(rng.randrange(cap+1) for _ in range(r))),F(rng.randrange(-4,5),3)) for u in roots for _ in range(25)])
   norm=vip(x,x); assert norm>0
   e1=e2=stage=flag=F(0)
   for u in roots:
    for c in range(cap):
     v=u+(c,); V={}
     for p in range(max(2,c+1),cap):
      e=eta(p,u,v); assert vip(e,e)==1
      for q in range(p+1,cap+1):
       t=vector([(cone(q-1,v),F(p-1,p)),(cone(q,v),-F(p-1,p))]);assert vip(t,t)==F((p-1)**2,p*p*(q-2)*(q-1))
       e1+=vip(t,t)*vip(e,x)**2; e2+=vip(t,x)**2
       w=wedge(e,t,x);V[p,q]=w;stage+=vip(w,w)
     for p in range(2,cap+1):
      for q in range(2,cap+1):
       w=add(V.get((p,q),()),V.get((p-1,q),()),-1);flag+=vip(w,w)
   assert e1<=norm*sum((F(1,p**r) for p in range(2,cap+1)),F(0))
   assert e2<=norm*sum((F(1,p**(r-1)) for p in range(2,cap+1)),F(0))
   assert stage<=2*(e1+e2) and flag<=4*stage
   assert flag<=F(17,6)*F(1,2**(r-4))*norm
   checks+=1
print('PASS arbitrary input-layer full-tail comparisons:',checks)
# Exact mixed-shift identity on finite edge-coordinate sets, including distinct starting grades.
checks=0
for p in range(2,6):
 for q in range(2,6):
  for n in range(4):
   for u,v in product(((0,),(1,),(0,0)),repeat=2):
    a={u+w for w in product(range(p),repeat=n)}; b={v+w for w in product(range(q),repeat=n)}
    assert len(a&b)==(min(p,q)**n if u==v else 0);checks+=1
print('PASS mixed shift exact descendant counts:',checks)
# Orthogonal centering increments; rational matrices on old and new labels.
def C(p,c,d):return (F(c==d)-F(1,p)) if p>=2 and max(c,d)<p else F(0)
def B(p,c,d):return C(p,c,d)-C(p-1,c,d)
checks=0
for p in range(2,13):
 for q in range(2,13):
  for c,d in product(range(max(p,q)),repeat=2):
   lhs=sum((B(p,c,j)*B(q,j,d) for j in range(max(p,q))),F(0));assert lhs==(B(p,c,d) if p==q else 0);checks+=1
 for c in range(p-1):
  if p>=3:assert sum((B(p,c,d)**2 for d in range(p)),F(0))==F(1,p*(p-1))
print('PASS exact centering matrix products:',checks)
for p in range(3,257):assert (p-1)*(F(1,p)-F(1,p-1))**2+F(1,p*p)==F(1,p*(p-1))
for m in range(3,12):
 for M in (4,10,50,256):
  b=lambda p:F(1,p**m)
  assert sum(( (q-2)*(b(q-1)-b(q)) for q in range(3,M+1)),F(0))==sum((b(p) for p in range(2,M)),F(0))-(M-2)*b(M)
assert F(12,7)**2>=F(17,6) and F(5,7)**2>=F(1,2) and 6+F(12,7)/(1-F(5,7))==12
assert 2*(73*7+144+7+4)==1332
print('PASS telescoping, shift difference and final rational constants')
