from fractions import Fraction as F
from random import Random
from math import prod, pi, sqrt
from collections import defaultdict
rng=Random(176)
def dot(x,y):return sum((a*y.get(k,F(0)) for k,a in x.items()),F(0))
def shift(x,n=1):return {k+n:v for k,v in x.items()}
def add(x,y,t=F(1)):
 z=defaultdict(F,x)
 for k,v in y.items():z[k]+=t*v
 return dict(z)
def energy(x):return dot(x,x)
counts=defaultdict(int)
for M in range(1,201):
 z={k:F(1) for k in range(M)};a={k:F((-1)**k) for k in range(M)}
 assert energy(z)==energy(a)==M
 assert energy(add(shift(z),z,-1))==energy(add(shift(a),a))==2
 assert energy(add(z,shift(z)))/4==F(2*M-1,2)
 assert energy(add(a,shift(a)))/4==F(1,2)
 if M%2==0:assert dot(z,a)==0
 counts['flat_and_alternating_defect']+=1
for _ in range(500):
 def packet():return {j:F(rng.randrange(-6,7),7) for j in sorted(rng.sample(range(0,40),rng.randrange(1,10))) if True}
 x={j:a for j,a in packet().items() if a};y={j:a for j,a in packet().items() if a}
 if not x or not y:continue
 delta=max(x)-min(y);k=max(-delta,0);l=max(delta,0)
 assert dot(shift(x,k),shift(y,l))==x[max(x)]*y[min(y)]!=0
 counts['finite_packet_cross_age_witness']+=1
for _ in range(120):
 x={k:F(rng.randrange(-8,9),9) for k in range(-25,20)}
 for n in range(20):
  b=sum((a*a for k,a in shift(x,n).items() if k>=0),F(0));c=sum((a*a for k,a in shift(x,n+1).items() if k>=0),F(0))
  assert c-b==x.get(-n-1,F(0))**2
  counts['capture_increment']+=1
for N in range(1,101):
 a=F(rng.randrange(-10,11),7);x={-j-1:a for j in range(N)}
 assert energy(x)==N*a*a
 for n in (0,N//2,N,N+2):assert sum((v*v for j,v in shift(x,n).items() if j>=0),F(0))==min(N,n)*a*a
 counts['stationary_finite_train']+=1
# Exact rational partial-fraction witness and analytical tail majorant (2/pi <= 2/3).
for p in range(4,49):
 k=p//4;Y=2*k;ys=[2*j for j in range(1,k+1)]
 v=[F(1,y*prod(y*y-z*z for z in ys if y!=z)) for y in ys];v2=sum(a*a for a in v)
 assert v2>0
 for l in range(k-1):assert sum(a*y**(2*l+1) for a,y in zip(v,ys))==0
 # Compare finitely many exact raw tail entries to pointwise bound, after common squared normalization.
 for m in range(p,p+120):
  if m%2:continue
  x=m+1;raw=sum(a*F(2*y,x*x-y*y) for a,y in zip(v,ys))
  upper=F(64,9)*k*Y*Y*F(1,x**4)*F(Y,x)**(4*k-4)
  assert raw*raw<=v2*upper
  counts['leakage_pointwise']+=1
 bound=F(256,243)*k*Y*Y*F(1,p**3)*F(1,2)**(4*k-4)
 assert bound<=F(16,243)*F(1,2)**(4*k-4)
 counts['exponential_bound']+=1
for p in range(2,257):
 raw=F(1)+F((-1)**(p-1),2*p+1)
 assert abs(raw)>=1-F(1,2*p+1)
 counts['max_leakage_witness']+=1
# Mod-8 obstruction to three rational squares after primitive denominator reduction.
for a in range(8):
 for b in range(8):
  for c in range(8):assert (a*a+b*b+c*c)%8!=7;counts['three_squares_mod8']+=1
# Iterated exact abstract outlet: no physical time and no square root in rational weighted carrier.
for _ in range(80):
 lam=F(rng.randrange(1,24),25);c=2*lam-1;v=F(4)*lam*(1-lam)
 x=F(1);out={}
 for n in range(1,30):
  out=shift(out);out[0]=x;x*=c
  assert x*x==c**(2*n) and x*x+v*energy(out)==1
  counts['generic_outlet_iteration']+=1
# Exact invariant-effect contrast for nearest-neighbor and analytic optimal symbol.
assert dot({0:F(1),1:F(1)},shift({0:F(1),1:F(-1)}))==1
print('PASS adjacent-age phase witness (unnormalized pairing 1)')
for k,v in counts.items():print('PASS',k,v)
print('Analytic optimum 2/pi =',2/pi,'(evaluation, not a numerical optimization proof)')
print('All tests are exact rational coordinate comparisons, not a native Omega evaluator or kernel checks.')
