"""Full longitudinal second moments at finite arity; exact local profile algebra."""
from fractions import Fraction as F
from collections import defaultdict
from functools import lru_cache
from pathlib import Path
from math import sqrt
from itertools import product
import sys

# Four inputs: binary and ternary contrasts and their corresponding radial profiles.
inputs=((2,(F(1,2),F(-1,2))), (3,(F(1),F(-1),F(0))), (2,(F(1,2),F(1,2))), (3,(F(1,3),)*3))

def local_profiles(N):
 a={p:F(p-1,p) for p in range(2,N+1)}
 norms={p:v*v for p,v in a.items()};norms[0]=F(0)
 stage={}
 for p in range(2,N+1):
  for c in range(p):
   stage[p,c]=tuple(a[p]*F(max(p,k),max(p,k)-1)*((t[c] if c<k else 0)-sum(t[:p])/p) for k,t in inputs)
 zero=(F(0),)*4
 fw=[defaultdict(F) for _ in inputs]; rw=[defaultdict(F) for _ in inputs]
 for q in range(3,N+1):
  G=F(1,(q-2)*(q-1))
  for c in range(q-1):
   rho=tuple((t[c] if c<k else 0)*(F(1,max(q-1,k)-1)-F(1,max(q,k)-1)) for k,t in inputs)
   for p in range(max(2,c+1),q+1):
    n=p if p<q else 0; o=p-1 if c<p-1 and p>2 else 0
    fn=norms[n];fo=norms[o];fr=(fn-fo)*G; nf=fn-fo if n else fo
    v=stage.get((n,c),zero);w=stage.get((o,c),zero)
    for i in range(4):
     fx=v[i]-w[i];rx=rho[i]
     kf=G*fx-fr*rx;kr=nf*rx-fr*fx
     if n and kf:fw[i][n,c]+=kf
     if o and kf:fw[i][o,c]-=kf
     if kr:rw[i][c,q-1]+=kr;rw[i][c,q]-=kr
 out=[]
 for w,r in zip(fw,rw):
  e=defaultdict(F);c=defaultdict(F,r)
  for p in range(2,N+1):
   avg=sum((w.get((p,i),F(0)) for i in range(p)),F(0))/p
   for i in range(p):
    v=a[p]*(w.get((p,i),0)-avg)
    if v:e[i]+=v;c[i,p]+=v
  out.append((dict(e),{k:v for k,v in c.items() if v}))
 return out

def local_ip(V,W):
 e,c=V;f,d=W
 ans=sum(v*f.get(i,0) for i,v in e.items())
 cg=defaultdict(dict);dg=defaultdict(dict)
 for (i,p),v in c.items():cg[i][p]=v
 for (i,p),v in d.items():dg[i][p]=v
 for i in cg.keys()&dg.keys():
  u,v=cg[i],dg[i];low=F(0);high=sum(b/F(q-1) for q,b in v.items());ks=sorted(u.keys()|v.keys())
  for p in ks:
   if p in v:low+=v[p];high-=v[p]/(p-1)
   if p in u:ans+=u[p]*(low/(p-1)+high)
 return ans

def radial_ip(p,V):
 e,c=V
 return (sum((v for i,v in e.items() if i<p),F(0))+sum((v/F(max(p,q)-1) for (i,q),v in c.items() if i<p),F(0)))/p

def root_input_ip(i,V):
 k,t=inputs[i];e,c=V
 return sum(t[j]*v for j,v in e.items() if j<k)+sum(t[j]*v/F(max(k,p)-1) for (j,p),v in c.items() if j<k)

def grade_sum(a,b,V,W):
 # Sum_{d>=1} <V,T_b^d W>, with T_b=b^{-1} sum of b child embeddings.
 # Only V's radial atoms at a child < b can contribute.
 e,c=V;vals={p:radial_ip(p,W)/b/(1-F(1,max(p,b))) for i,p in c if i<b}
 return sum(v*vals[p] for (i,p),v in c.items() if i<b)

def infinite_pair(a,b,V,W):
 return (local_ip(V,W)+grade_sum(a,b,V,W)+grade_sum(b,a,W,V))/(1-F(1,max(a,b)))

def cross_root(V,b,W,t):
 e,c=V;vals={p:radial_ip(p,W)/(1-F(1,max(p,b))) for i,p in c if i<len(t)}
 return sum(t[i]*v*vals[p] for (i,p),v in c.items() if i<len(t))

def second_pair(a,b,V,W,Ra,Rb,ta,tb):
 return local_ip(V,W)+cross_root(V,b,Rb,tb)+cross_root(W,a,Ra,ta)+sum(x*y for x,y in zip(ta,tb))*infinite_pair(a,b,Ra,Rb)

def first_pair(i,j,V,W,Ra,Rb):
 a,ta=inputs[i];b,tb=inputs[j]
 # <h_i, L_N h_j>. Root contribution plus the radial tails of h_i against the forward sum.
 return root_input_ip(i,W)+sum(x*y for x,y in zip(ta,tb))*radial_ip(a,Rb)/(1-F(1,max(a,b)))

# Finite spatial check against the archived exact atom Gram, independently of the
# closed geometric-series summation. No full profile plots are executed.
def verify_small(N,prof):
 root=Path(__file__).resolve().parents[2]
 source=(root/'Phase3_0163/ANALYTIC_EVIDENCE/FULL_INTERACTION.py').read_text().split('# Edge (0, child endpoint, 0), radial cone (1, root, arity).',1)[1].split('# Exact source-formula consistency:',1)[0]
 ns={'F':F,'lru_cache':lru_cache};exec(source,ns)
 edge,cone,vec,ip=[ns[k] for k in ('edge','cone','vector','vip')]
 def shift(V,w):
  e,c=V
  return vec([(edge(w+(i,)),v) for i,v in e.items()]+[(cone(p,w+(i,)),v) for (i,p),v in c.items()])
 # Exact overlap of the first grade and its shifted continuations for all four pairs.
 for a,b in product((2,3),repeat=2):
  V=prof[a];W=prof[b]
  assert local_ip(V,W)==ip(shift(V,()),shift(W,()))
  for d in (1,2,3):
   actual=sum(ip(shift(V,()),shift(W,w)) for w in product(range(b),repeat=d))/b**d
   expected=sum(v*radial_ip(p,W)*F(1,b)*F(1,max(p,b))**(d-1) for (i,p),v in V[1].items() if i<b)
   assert actual==expected,(a,b,d)
 print('PASS: independent exact shifted-profile overlaps, arity',N,flush=True)

def compute(N):
 V,W,Ra,Rb=local_profiles(N)
 tx=inputs[0][1];ty=inputs[1][1]
 a=first_pair(0,0,V,V,Ra,Ra);xy=first_pair(0,1,V,W,Ra,Rb);yy=first_pair(1,1,W,W,Rb,Rb)
 assert xy==first_pair(1,0,W,V,Rb,Ra)
 b=xy-F(3,2)*a;d=yy-3*xy+F(9,4)*a
 aa=second_pair(2,2,V,V,Ra,Ra,tx,tx)
 ab=second_pair(2,3,V,W,Ra,Rb,tx,ty)
 bb=second_pair(3,3,W,W,Rb,Rb,ty,ty)
 az=ab-F(3,2)*aa;zz=bb-3*ab+F(9,4)*aa
 # Orthogonality to P_2 descendants follows from invariance under their binary swaps.
 f2=aa-a*a;fd=az-a*b;dz2=zz-b*b
 assert all(isinstance(v,F) for v in (a,b,d,f2,fd,dz2))
 assert f2>=0 and dz2>=0 and f2*dz2>=fd*fd
 return (a,b,d),(f2,fd,dz2),(V,W,Ra,Rb)

# Rational certification from 70 Gamma_q norm and the q-wise energy estimates.
# qx<=3 Gamma, qz<=2 Gamma. Thus the action errors for x,z are <= sqrt(210)/(N-1), sqrt(140)/(N-1).
# Rational overestimates 15/(N-1),12/(N-1), respectively.
def ceilroot_fraction(x,den=10**8):
 from math import isqrt
 n=isqrt((x.numerator*den*den)//x.denominator)
 if F(n*n,den*den)<x:n+=1
 return F(n,den)

def floorroot_fraction(x,den=10**8):
 from math import isqrt
 return F(isqrt((x.numerator*den*den)//x.denominator),den)

def rounded(v,up=False,places=6):
 fac=10**places; n=(v.numerator*fac)//v.denominator
 if up and n* v.denominator!=v.numerator*fac:n+=1
 return n/fac

if __name__=='__main__':
 for N in (3,4):
  first,second,prof=compute(N);verify_small(N,prof);assert first==( (F(1,2),-F(3,32),F(9,32)) if N==3 else (F(1403,1944),-F(349,2592),F(577,1296)) );print('N',N,'first exact',first,'second exterior exact',second,flush=True)
 for N in (8,16,32,64):
  first,second,_=compute(N);a,b,d=first;f2,fd,dz2=second
  print('N',N,'first',tuple(float(v) for v in first),'second exterior',tuple(float(v) for v in second),flush=True)
  if N!=64:continue
  # exact finite-arity Galerkin trial v=alpha z; no spatial truncation.
  # The upper and lower full norm bounds use the exterior residual against the full D.
  c=F(7,16);n=F(3,4);M=F(70)
  a_hi=a+F(3,N-1);b_lo=abs(b);d_hi=d+F(2,N-1)
  for s in (F(4),F(1),F(1,4),F(1,8),F(1,16),F(1,64),F(1,256)):
   alpha=b/(d+s*n)
   # r_N=f_N-(D_N+s)v. Pair f_N,z=b; pair D_N z,z=d.
   r2=f2-2*alpha*(fd+s*b)+alpha*alpha*(dz2+2*s*d+s*s*n)
   assert r2>=0
   eps=ceilroot_fraction(r2)+(15+12*abs(alpha))/(N-1)
   vnlo=abs(alpha)*floorroot_fraction(n);vnhi=abs(alpha)*ceilroot_fraction(n)
   norm_lower=max(F(0),vnlo-eps/s)
   # dual test <z,f> and computed norm of (D+s)z
   denom=ceilroot_fraction(dz2+2*s*d+s*s*n)+F(12,N-1)
   norm_lower=max(norm_lower,b_lo/denom)
   norm_upper=min(vnhi+eps/s,ceilroot_fraction((a_hi-c)/(4*s)),(ceilroot_fraction(f2)+F(15,N-1))/s)
   # residual bound also certifies sigma, but static upper may dominate
   Jlo=2*abs(alpha)*abs(b)-alpha*alpha*(d_hi+s*n)
   Jhi=2*abs(alpha)*(abs(b)+F(1,4*(N-1)))-alpha*alpha*(d+s*n)
   sig_lo=max(Jlo,b*b/(d_hi+s*n));sig_hi=min(a_hi-c,Jhi+eps*eps/s,(ceilroot_fraction(f2)+F(15,N-1))**2/s)
   print('s',s,'residual <=',rounded(eps,True),'sigma',rounded(sig_lo),rounded(sig_hi,True),'outside norm',rounded(norm_lower),rounded(norm_upper,True),flush=True)
 print('PASS: exact all-grade second moment calculation; arity-certified residual and norm enclosures.')
