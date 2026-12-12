from fractions import Fraction as F
from random import Random
from collections import Counter
rng=Random(173)
def norm2(x): return sum((v*v for v in x.values()), F(0))
def add(x,y):
 return {k:x.get(k,F(0))+y.get(k,F(0)) for k in x.keys()|y.keys() if x.get(k,F(0))+y.get(k,F(0))}
def neg(x): return {k:-v for k,v in x.items() if v}
def sub(x,y): return add(x,neg(y))
def step(x,channels=None):
 return {(k[0]+1,k[1]) if isinstance(k,tuple) and (channels is None or k[1] in channels) else k:v for k,v in x.items() if v}
def back(x):return {(k[0]-1,k[1]) if isinstance(k,tuple) else k:v for k,v in x.items() if v}
def P(x,channel=None):return {k:v for k,v in x.items() if v and ((isinstance(k,tuple) and k[0]>=0 and (channel is None or k[1]==channel)) or (k=='out spectator' and channel is None))}
def J(x,cutoff=None):
 return {(k[0], k[1]^1):v*(1 if k[1]%2==0 else -1) for k,v in x.items() if isinstance(k,tuple) and v and (cutoff is None or -cutoff-1<=k[0]<=cutoff)}
checks=Counter()
for m in (1,2,3,4,5,6):
 for _ in range(120):
  x={(k,a):F(rng.randrange(-7,8),rng.randrange(1,8)) for k in range(-9,10) for a in range(m)}
  x.update({'out spectator':F(2,7),'in spectator':F(3,8)})
  x={k:v for k,v in x.items() if v}
  entry={k:v for k,v in x.items() if isinstance(k,tuple) and k[0]==-1}
  assert sub(back(P(step(x))),P(x))==entry
  assert norm2(P(step(x)))-norm2(P(x))==norm2(entry)
  for a in range(m):
   assert sub(back(P(step(x),a)),P(x,a))=={k:v for k,v in entry.items() if k[1]==a}
  checks['capture']+=1
  if m%2==0:
   active={k:v for k,v in x.items() if isinstance(k,tuple)}
   assert J(J(x))==neg(active) and norm2(J(x))==norm2(active)
   assert J(step(x))==step(J(x)) and J(P(x))==P(J(x))
   for l in range(8):
    n=l+1+rng.randrange(1,4)
    tail={k:v for k,v in active.items() if not -l-1<=k[0]<=l}
    assert norm2(sub(J(x,n),J(x,l)))<=norm2(tail)
    checks['tail']+=1
   checks['paired_J']+=1
# Exact finite window wrap leakage on arbitrary output states, with spectator.
for l in range(12):
 for _ in range(30):
  x={(k,0):F(rng.randrange(-7,8),rng.randrange(1,8)) for k in range(0,20)}
  x['out spectator']=F(2,3);x={k:v for k,v in x.items() if v}
  def window(x):return {(((-l-1 if k[0]==l else k[0]+1),k[1]) if isinstance(k,tuple) and -l-1<=k[0]<=l else k):v for k,v in x.items()}
  y=window(x); coeff=x.get((l,0),F(0));assert sub(y,P(y))==({(-l-1,0):coeff} if coeff else {})
  checks['wrap']+=1
for k in range(15):
 for a in (0,1):
  x={(k,a):F(1)}
  assert norm2(sub(P(J(x),0),J(P(x,0))))==1
  checks['individual_cut_gap']+=1
# Arithmetic step of the general long-run spectral bound and sharp finite cycle.
for r in range(1,41):
 for _ in range(100):
  a=F(rng.randrange(0,101),100);b=F(rng.randrange(0,101),100)*(1-a)
  assert (r+1)**2*a*b <= r*r*a+b
  checks['retention_scalar']+=1
 for n in (1,2,5,10):
  assert F(sum(k%(r+1)!=0 for k in range(1,n*(r+1)+1)),n*(r+1))==F(r,r+1)
  checks['retention_cycle']+=1
for k,v in checks.items():print('PASS',k,v)
print('All tests are exact rational finite-support or scalar comparisons of the stated relations, not a native kernel run or an independent Omega evaluator.')
