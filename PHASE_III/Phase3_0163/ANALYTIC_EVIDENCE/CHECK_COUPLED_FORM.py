"""Exact scalar checks on the supplied full-tail radial Gram evaluator.
No Lean execution; no assertion of a global all-arity gap.
"""
from pathlib import Path
from fractions import Fraction as F
from itertools import product
import random
p=Path(__file__).with_name('FULL_INTERACTION.py')
ns={'__file__':str(p)}
exec(compile(p.read_text().split('# Exact source-formula consistency:')[0],str(p),'exec'),ns)
eta,profile,vip,vector,lam,exact_norm=[ns[n] for n in ('eta','profile','vip','vector','lam','exact_norm')]
def combine(*pairs):return vector((a,c*s) for v,s in pairs for a,c in v)
def action(a,b,x):return combine((a,vip(b,x)),(b,-vip(a,x)))
checks=0
for p in range(2,9):
 for q in range(2*p,2*p+7):
  for k in range(1,5):
   v=(0,)*k;a,b=eta(p,(),v),profile(p,q,v);l=lam(p,q,k);g=l*(1-l)
   assert g>=F(1,3*(p+1))*(1-F(1,p**(2*k)))
   for x in (a,b,combine((a,F(3,5)),(b,F(-2,7)))):
    y=action(a,b,x);assert vip(y,y)*vip(a,a)>=g*vip(a,x)**2
    checks+=1
print('Uniform fixed-path tail bound and commutator energy:',checks,'PASS')
checks=0;frames=0
rng=random.Random(163)
for p in range(2,9):
 q=p+1;l=lam(p,q,1);g=l*(1-l);gamma=F(p,p-1)*g
 assert gamma==F(1,p*p)*(1-F(p-1,p**3))
 anchors=[(),(0,),(1,),(0,0)]
 es=[[eta(p,u,u+(c,)) for c in range(p)] for u in anchors]
 for i,block in enumerate(es):
  for c,d in product(range(p),repeat=2):
   assert vip(block[c],block[d])==(1 if c==d else -F(1,p-1));frames+=1
  for j in range(i):
   for a,b in product(block,es[j]):assert vip(a,b)==0;frames+=1
 for t in range(12):
  x=combine(*[(e,F(rng.randrange(-6,7),7)) for block in es for e in block])
  en=F(0)
  for u,block in zip(anchors,es):
   for c,a in enumerate(block):
    # Directed action on the p-sector: the radial profile has p-projection lambda*a.
    b=profile(p,q,u+(c,));assert vip(a,b)==l and vip(a,a)==1
    y=combine((a,l*vip(a,x)),(b,-vip(a,x)))
    assert vip(y,y)==g*vip(a,x)**2
    en+=vip(y,y)
  assert en==gamma*vip(x,x);checks+=1
 print('p',p,'lambda',l,'coupling edge',gamma)
print('Haar simplex and inter-block pairings:',frames,'PASS')
print('Directed coupled energy exact frame identity:',checks,'PASS')
checks=0
for n in range(1,33):
 x={i:(1 if i<n else -1) for i in range(2*n)}
 # Two disjoint boxes must be separated by one empty site to have four boundaries.
 x={**{i:1 for i in range(n)},**{i:-1 for i in range(n+1,2*n+1)}}
 d={i:x.get(i-1,0)-x.get(i,0) for i in range(2*n+2)}
 assert sum(v*v for v in x.values())==2*n and sum(v*v for v in d.values())==4
 assert F(7,32)+F(2,n)==(F(7,32)*2*n+4)/(2*n);checks+=1
print('Signed-box lower-edge approximants:',checks,'PASS')
anchors=[(0,)*n+(1,) for n in range(8)]
checks=0
for u,v in product(anchors,repeat=2):
 a=(2,u,u+(0,));b=(3,v,v+(0,));assert exact_norm(a,b)==(F(7,32) if u==v else 0);checks+=1
print('Uniformly separated metric family scalar checks:',checks,'PASS')
# Mixed-arity high-label contrast: all smaller-arity Haar blocks are blind.
# Parent roots (0,0), ancestors, disjoint roots, and descendants in both high branches.
checks=0;orth=0;spine=0
for k in range(2,9):
 q=k+2;u=(0,0)
 x=combine((eta(q,u,u+(k,)),F(1)),(eta(q,u,u+(k+1,)),F(-1)))
 assert vip(x,x)==F(2*q,q-1)
 roots=[(),(0,),u,(1,),(0,1),(0,0,0)]
 for b in (k,k+1):
  roots.extend([u+(b,),u+(b,0),u+(b,1),u+(b,0,0),u+(b,1,1)])
 for p in range(2,k+1):
  for v in roots:
   for c in range(p):
    assert vip(x,eta(p,v,v+(c,)))==0;checks+=1
  # Orthogonality of local p-Haar blocks at arbitrary sampled anchors.
  for i,v in enumerate(roots):
   for w in roots[:i]:
    assert vip(eta(p,v,v+(0,)),eta(p,w,w+(p-1,)))==0;orth+=1
 xs=[]
 for j in range(7):
  v=(0,)*j
  xs.append(combine((eta(q,v,v+(k,)),F(1)),(eta(q,v,v+(k+1,)),F(-1))))
 for i,v in enumerate(xs):
  for j,w in enumerate(xs):
   assert vip(v,w)==(F(2*q,q-1) if i==j else 0);spine+=1
print('High-label versus lower arity exact pairings:',checks,'PASS')
print('All-anchor fixed-arity Haar block sample orthogonality:',orth,'PASS')
print('Longitudinal high-label block Gram checks:',spine,'PASS')
