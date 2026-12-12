from fractions import Fraction as Q
from itertools import product
import random

counts = {}
def check(kind, cond):
    assert cond, kind
    counts[kind] = counts.get(kind, 0) + 1

# Transcription of omegaSectorScan, omegaNoteDecay, r248Input,
# r248Constant and r249NormSq. Words are stored newest-letter first.
def scan(p,w):
    if not w: return True,0
    inside,k=scan(p,w[1:])
    return (True,k+1) if inside and w[0]<p else (False,k)
def decay(q,k):
    if not k:return Q(1)
    return Q(1,q)*decay(q,k-1)
def norm(p,k):
    if not k:return Q(0)
    return Q(1,p)*Q(1,p)*norm(p,k-1)+1
def pot(p,q,w):
    return Q(1,p)*(1-decay(p,scan(p,w)[1]))+Q(p-1,p)*Q(1,q-1)*decay(q,len(w))
def edge(p,q,w,c,k):
    if c>=q or any(j>=q for j in w):return Q(0)
    return norm(p,k)*(pot(p,q,w)-pot(p,q,(c,)+w))

for p in range(2,8):
 for k in range(1,5):
  C=norm(p,k)*Q(p-1,p)
  for q in range(p,p+8):
   for c in range(p,p+9):
    check('root extra',edge(p,q,(),c,k)==(C/q if c<q else 0))
   for n in range(8):
    w=tuple((j%p) for j in range(n))
    check('pure profile',edge(p,q,w,0,k)==C*(Q(1,q)**(n+1)-Q(1,p)**(n+1)))
    if q>p:
     w=(0,)*n+(p,)
     check('frozen profile',edge(p,q,w,0,k)==C*Q(1,q)**(n+2))
    check('zero stage',edge(p,p,(0,)*n,0,k)==0)
  for n,j in product(range(8),repeat=2):
   q=p+j
   z=edge(p,q,(),p+n,k)-edge(p,q,(),p+n+1,k)
   check('probe',z==(C/q if j==n+1 else 0))
  # Triangular isolation on the newly admitted branch, not merely a power-sum identity.
  rng=random.Random(p*100+k)
  for N in range(1,7):
   ds=[Q(rng.randint(-9,9),rng.randint(1,7)) for _ in range(N)]
   for depth in (2,4,8):
    for i in range(N,0,-1):
     w=(0,)*(depth-2)+(p+i-1,)
     vals=[edge(p,p+j,w,0,k) for j in range(1,i+1)]
     check('lower stages omitted',all(v==0 for v in vals[:-1]))
     check('isolated pivot',vals[-1]==C*Q(1,p+i)**depth and vals[-1]>0)
     check('triangular recovery',sum(a*v for a,v in zip(ds[:i],vals))/vals[-1]==ds[i-1])
  # Normalization of one-leaf shell coupling: squared coefficient, no square root needed.
  for q in range(p,p+20):
   delta=edge(p,q+1,(),0,k)-edge(p,q,(),0,k)
   K=(norm(p,k)*Q(1,p)*(p-1)*Q(1,p))*(p-1)*norm(p,k)
   check('energy constant',K==C*C)
   inc=K*(Q(1,q-1)-Q(1,q))
   sq=delta*delta/(4*inc)
   check('shell squared coefficient',sq==Q(q-1,4*q*(q+1)**2))
   check('shell tail bound term',sq<=Q(1,4*q*(q+1)))
# Independent difference-elimination simulation on rational sequences.
for m in range(1,9):
 for K0 in (0,1,7):
  bases=[Q(1,i+2) for i in range(m)]
  coeff=[Q((-1)**i*(i+1),i+2) for i in range(m)]
  for i,q in enumerate(bases):
   vals=[sum(a*r**(K0+j) for a,r in zip(coeff,bases)) for j in range(m)]
   denom=q**K0
   for r in bases:
    if r==q:continue
    vals=[v1-r*v0 for v0,v1 in zip(vals,vals[1:])]
    denom*=q-r
   check('difference elimination',denom!=0 and vals==[coeff[i]*denom])
for name,count in sorted(counts.items()):print(name,count,'PASS')
print(sum(counts.values()),'PASS (exact finite transcription/model checks; not Lean semantics or universal proof)')
