from fractions import Fraction as F
from pathlib import Path
from functools import lru_cache
from itertools import product
import sympy as S
from math import sqrt
p,q=S.symbols('p q',integer=True,positive=True); g=S.symbols('g',positive=True)
R=S.Rational
# Independent expansion of each input's coefficients on arms. No import of the previous row table.
def coeff(a,c,rad):
 return (R(1,a) if c<a else 0) if rad else ([R(1,2),-R(1,2)] if a==2 else [S.Integer(1),S.Integer(-1),0])[c] if c<a else 0

def stage(t,c,a,rad):
 if t==0:return S.Integer(0)
 mx=max(int(t),a) if t.is_number else t
 total=sum(coeff(a,i,rad) for i in range(min(int(t),a))) if t.is_number else int(rad)
 return (1-1/t)*mx/(mx-1)*(coeff(a,c,rad)-total/t)

def wedge(t,o,c,a,b,rad,gamma=g,child=None):
 t=S.sympify(t);o=S.sympify(o)
 u=(1-1/t)**2 if t else 0;v=(1-1/o)**2 if o else 0
 n=u-v if t else v
 ar=stage(t,c,a,rad)-stage(o,c,a,rad);br=stage(t,c,b,rad)-stage(o,c,b,rad)
 # q>=4: rho read equals gamma * arm coefficient for a=2,3. q=3: ternary input read is zero.
 ra=gamma*coeff(a,c,rad) if child!=3 or a==2 else 0
 rb=gamma*coeff(b,c,rad) if child!=3 or b==2 else 0
 fr=(u-v)*gamma
 return S.factor(n*ra*rb+gamma*ar*br-fr*(ra*br+rb*ar))

def both(t,o,c,a,b,gamma=g,child=None):
 fac=1 if a==b==2 else R(3,2) if a!=b else 3
 return wedge(t,o,c,a,b,False,gamma,child)+fac*wedge(t,o,c,a,b,True,gamma,child)
rows={}; first={}
for a,b in [(2,2),(2,3),(3,3)]:
 base=[S.factor(sum(both(t,t-1 if c<t-1 and t>2 else 0,c,a,b) for c in range(t))) for t in (2,3)]
 row=S.factor(sum(both(p,p-1,c,a,b) for c in range(3))+(p-4)*both(p,p-1,3,a,b)+both(p,0,3,a,b))
 diag=S.factor(sum(both(0,q-1,c,a,b) for c in range(3))+(q-4)*both(0,q-1,3,a,b))
 rows[a,b]=[*base,row,diag]
 first[a,b]=S.factor(sum(both(2,0,c,a,b,R(1,2),3)+both(0,2,c,a,b,R(1,2),3) for c in range(2)))
 print('pair',a,b,'q=3',first[a,b],'q>=4 rows',rows[a,b],flush=True)
xx,xy,yy=[rows[k] for k in [(2,2),(2,3),(3,3)]]
zz=[S.factor(y-3*b+R(9,4)*a) for a,b,y in zip(xx,xy,yy)]
bb=[S.factor(b-R(3,2)*a) for a,b in zip(xx,xy)]
assert bb==[-g*g/16,g*(13*g-36)/144,0,0]
assert S.simplify(zz[0]-5*g*g/48)==0 and S.simplify(zz[1]-g*(72-13*g)/144)==0
assert S.simplify(zz[2]-R(3,4)*xx[2])==0 and S.simplify(zz[3]-R(3,4)*xx[3])==0
assert S.simplify(S.apart(xx[2],p)-(-7*g*g/(p-1)**2+2*g*g/(p-1)**3-g*g/p**2+2*g*g/p**3+g*(10*g+1)/(p*(p-1))))==0
first_b=first[2,3]-R(3,2)*first[2,2];first_z=first[3,3]-3*first[2,3]+R(9,4)*first[2,2]
assert first_b==-R(3,32)
print('derived q=3: a,b,d=',first[2,2],first_b,first_z,'; q>=4 b and d rows',bb,zz,flush=True)

def fraction(r):return F(int(S.numer(r)),int(S.denom(r)))
def totals(N):
 aa,bb,dd=map(fraction,(first[2,2],first_b,first_z)); h2=F(0);h3=F(0)
 for j in range(4,N+1):
  G=F(1,(j-2)*(j-1));
  # h2/h3 aggregate p=4..j-1 of the two reciprocal terms
  if j>4:
   k=j-1;h2+=-F(7,(k-1)**2)-F(1,k*k);h3+=F(2,(k-1)**3)+F(2,k**3)
  old=G*(10*G+1)*(F(1,3)-F(1,j-1))+G*G*(h2+h3)
  diag=G*F(j-2,j-1)*(1-G*F((j-2)*(j-3),(j-1)**2))
  qa=G/2+G*(7*G+9)/54+old+diag
  qb=-G/4+G*G/36
  qd=5*G*G/48+G*(72-13*G)/144+F(3,4)*(old+diag)
  assert 0<=qa<=3*G and 0<=qd<=2*G
  aa+=qa;bb+=qb;dd+=qd
 return aa,bb,dd
# independent exact atom Gram for actual full-tail R249 vectors, not finite-depth truncation.
root=Path(__file__).resolve().parents[2]
source=(root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py').read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
ns={'F':F,'lru_cache':lru_cache};exec(source,ns)
edge,cone,vec,ip,eta=[ns[k] for k in ('edge','cone','vector','vip','eta')]
def minus(x,y):return vec(list(x)+[(k,-c) for k,c in y])
def scale(s,x):return vec([(k,s*c) for k,c in x])
x=eta(2,(),(0,)); y=minus(eta(3,(),(0,)),eta(3,(),(1,))); z=minus(y,scale(F(3,2),x))
assert (ip(x,x),ip(y,y),ip(x,y),ip(z,z))==(1,3,F(3,2),F(3,4))
def local(q,u,vectors):
 # Apply each actual flag commutator as a difference of two actual wedges,
 # then pair the result vectors directly using the full-tail atom Gram.
 result=[F(0)]*3
 for c in range(q-1):
  v=u+(c,); rho=minus(vec([(cone(q-1,v),F(1))]),vec([(cone(q,v),F(1))])); old=()
  for p in range(2,q+1):
   new=scale(F(p-1,p),eta(p,u,v)) if c<p and p<q else ()
   f=minus(new,old);old=new
   if not f:continue
   wx,wy=(minus(scale(ip(rho,h),f),scale(ip(f,h),rho)) for h in vectors)
   result[0]+=ip(wx,wx);result[1]+=ip(wx,wy);result[2]+=ip(wy,wy)
 return result
for j in range(3,9):
 root_vals=local(j,(),(x,y)); deep=[sum(v) for v in zip(*(local(j,(c,),(x,y)) for c in (0,1)))];
 a=root_vals[0]+2*deep[0];b=root_vals[1]+F(3,2)*deep[1];d=root_vals[2]+F(3,2)*deep[2]
 expect=(a,b-F(3,2)*a,d-3*b+F(9,4)*a)
 computed=totals(j) if j==3 else tuple(v-w for v,w in zip(totals(j),totals(j-1)))
 assert expect==computed,(j,expect,computed)
 print('actual full-profile commutator vectors, q=',j,'PASS',flush=True)
N=256
a,b,d=totals(N); A=a+F(3,N-1); B=abs(b)+F(1,4*(N-1)); D=d+F(2,N-1)
# exact rational outer enclosures: decimal values rounded outwards for display

def rounded(v,up=False,places=6):
 fac=10**places; n=(v.numerator*fac)//v.denominator
 if up and n* v.denominator!=v.numerator*fac:n+=1
 return n/fac
print('arity cutoff',N,'full a in',rounded(a),rounded(A,True),'|b| in',rounded(abs(b)),rounded(B,True),'d in',rounded(d),rounded(D,True),flush=True)
assert a>F(7,16) and d>0 and b<0
# Exact rational certificates on the actual exterior scalar response. All arithmetic intervals
# use full grade sums and an analytic arity tail, not an assumed spectral gap.
M=F(144); c=F(7,16); n=F(3,4); Jmax=A-c
for s in (F(1),F(1,4),F(1,8),F(1,16),F(1,64),F(1,256)):
 lower= b*b/(D+s*n)
 upper=Jmax
 # norm lower by dual test z; D^2<=M D. Upper from weighted measure f= D^(1/2)g and sigma(0)<=a-c.
 normlo=b*b/((M+2*s)*D+s*s*n)
 normhi=Jmax/(4*s)
 # Galerkin candidate from exact mid data, and error bound in ambient norm via variational residual.
 alpha=b/(d+s*n)
 assert alpha<0
 # J(v)=2 alpha b_full-alpha^2(d_full+s*n), interval using |b_full|>=|b|.
 J=2*abs(alpha)*abs(b)-alpha*alpha*(D+s*n)
 error2=(upper-J)/s
 assert error2>=0 and lower<=upper and normlo<=normhi
 print('s',s,'sigma',rounded(lower),rounded(upper,True),'norm2',rounded(normlo),rounded(normhi,True),'trial alpha',rounded(alpha),'energy residual radius^2 <=',rounded(error2,True),flush=True)
print('PASS: independent symbolic rows; actual full-tail profile vectors q=3..8; certified scalar enclosures on analytic realization.')
