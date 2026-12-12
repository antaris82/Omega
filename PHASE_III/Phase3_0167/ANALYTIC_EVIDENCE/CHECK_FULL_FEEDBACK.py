from fractions import Fraction as F
from functools import lru_cache
from pathlib import Path
R=Path(__file__).resolve().parents[2]
source=(R/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py').read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
ns={'F':F,'lru_cache':lru_cache};exec(source,ns)
edge,cone,vec,ip,eta=[ns[k] for k in ('edge','cone','vector','vip','eta')]
def minus(x,y):return vec(list(x)+[(k,-c) for k,c in y])
def scale(s,x):return vec([(k,s*c) for k,c in x])
x=eta(2,(),(0,)); y=minus(eta(3,(),(0,)),eta(3,(),(1,)))
a=ip(x,y); z=minus(y,scale(a,x)); print('xy',a,'yy',ip(y,y),'zz',ip(z,z),flush=True)
# Compare actual full-tail commutators at cuts 0 and 1, all other cuts by geometric law.
def calc(q,u,x,y):
 ans=F(0); xx=F(0); yy=F(0)
 for c in range(q-1):
  v=u+(c,); rho=minus(vec([(cone(q-1,v),F(1))]),vec([(cone(q,v),F(1))])); rr=ip(rho,rho); rx=ip(rho,x); ry=ip(rho,y)
  old=()
  for p in range(2,q+1):
   new=scale(F(p-1,p),eta(p,u,v)) if c<p and p<q else ()
   f=minus(new,old);old=new
   if not f:continue
   fx=ip(f,x);fy=ip(f,y);ff=ip(f,f);fr=ip(f,rho)
   ans+=ff*rx*ry+rr*fx*fy-fr*(rx*fy+fx*ry)
   xx+=ff*rx*rx+rr*fx*fx-2*fr*rx*fx
   yy+=ff*ry*ry+rr*fy*fy-2*fr*ry*fy
 return ans,xx,yy
assert a==F(3,2) and ip(x,x)==1 and ip(y,y)==3 and ip(z,z)==F(3,4) and ip(x,z)==0
for q in range(3,13):
 c0=calc(q,(),x,y); c1=[sum(t) for t in zip(*(calc(q,(b,),x,y) for b in (0,1)))];
 Qxy=c0[0]+F(3,2)*c1[0];Qxx=c0[1]+2*c1[1]; G=F(1,(q-2)*(q-1)); expected=-F(3,32) if q==3 else -G/4+G*G/36; assert Qxy-a*Qxx==expected; print(q,expected,flush=True)
# Explicitly check geometric scaling at two deeper grades using the original atom Gram.
from itertools import product
for q in (3,4,5):
 v1=[sum(t) for t in zip(*(calc(q,(b,),x,y) for b in (0,1)))];
 for depth in (2,3):
  vals=[sum(t) for t in zip(*(calc(q,b,x,y) for b in product((0,1),repeat=depth)))];
  assert vals[0]==v1[0]*F(1,3**(depth-1)) and vals[1]==v1[1]*F(1,2**(depth-1))
# Rational lower certificate avoids irrational arithmetic.
b=F(7,32)-F(1,432); assert b==F(187,864) and b*b*F(4,3)==F(34969,559872)
# Independence check on the prior finite witness epsilon.
lam=lambda p:F(p-1,p**3)
assert (F(7,16)-F(27,127))/(64+16*128/lam(128))==F(457,68719606784)
print('PASS: exact actual-profile q rows 3..12, deeper grade scaling, rational feedback lower bound and prior epsilon.')
