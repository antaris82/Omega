#!/usr/bin/env python3
"""Exact scalar and actual radial-profile checks; not an infinite-operator kernel proof."""
from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
from itertools import product
root=Path(__file__).resolve().parents[2]
ns={'F':F,'lru_cache':lru_cache}
legacy=root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py'
source=legacy.read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
exec(compile(source,str(legacy),'exec'),ns)
eta,cone,vector,vip=(ns[k] for k in ('eta','cone','vector','vip'))
lam=lambda p:F(p-1,p**3)
c=lambda p:(1-lam(p))/ (p*(p-1))
assert c(2)==F(7,16)
assert [c(p) for p in (2,3,4,5,8)]==[F(7,16),F(25,162),F(61,768),F(121,2500),F(505,28672)]
checks=0
for p in range(2,13):
 e=eta(p,(),(0,)); assert vip(e,e)==1
 for d in range(p):
  f=eta(p,(),(d,)); assert vip(e,f)==(1 if d==0 else -F(1,p-1));checks+=1
 for q in range(p+1,p+9):
  t=vector([(cone(q-1,(0,)),F(p-1,p)),(cone(q,(0,)),-F(p-1,p))])
  delta=F((p-1)**2,p*p*(q-2)*(q-1))
  assert vip(t,t)==vip(e,t)==delta
  z=vector(list(t)+[(a,-delta*b) for a,b in e]);assert vip(e,z)==0 and vip(z,z)==delta*(1-delta)
  for x in (e,t,eta(p,(),(1,))):
   w=vector([(a,b*vip(t,x)) for a,b in e]+[(a,-b*vip(e,x)) for a,b in t])
   assert vip(w,w)==delta*(1-delta)*vip(e,x)**2+vip(z,x)**2
   checks+=1
 for N in (p+1,p+4,2*p,64):
  ds=[F((p-1)**2,p*p*(q-2)*(q-1)) for q in range(p+1,N+1)]
  assert sum(ds)==F(p-1,p*p)*(1-F(p-1,N-1))
  assert sum(d*(1-d) for d in ds)*F(p,(p-1)**2)>=c(p)*(1-F(p-1,N-1))
  checks+=1
print('PASS actual radial wedge, simplex and finite lower-bound cases:',checks)
for a in (3,4,8,16,32,64,128):
 e=eta(2,(),(0,));f=eta(a,(),(0,));g=eta(a,(),(a-2,));h=eta(a,(),(a-1,))
 assert vip(e,f)==F(a,2*(a-1))
 assert vip(f,g)==vip(f,h)==vip(g,h)==-F(1,a-1)
 d=vector(list(g)+[(i,-v) for i,v in h]);assert vip(d,d)==F(2*a,a-1)
print('PASS actual finite witness overlaps, arities through 128')
a=128; eps=(c(2)-F(27,a-1))/(64+16*a/lam(a));assert eps>0
print('finite family:',2*a+4,'epsilon_*:',eps,'approx',float(eps))
assert F(1,8)/(c(2)+F(1,8))==F(2,9)
assert F(1,8)/(144+F(1,8))==F(1,1153)
assert F(7,2)*(1-F(5,7))==1 and F(5,7)**2>=F(1,2)
assert (8-F(49,8))**2*6 >= F(7,2)**2
assert F(7,2)+6<10 and F(7,4)+8<10
assert 1+100*F(1,2)==51 and 2*(51*6+100+6+4)==832
print('PASS exact revised tail constants and binary full-read bounds')
