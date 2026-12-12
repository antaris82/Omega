from fractions import Fraction as Q
from collections import Counter
from random import Random
counts=Counter()
def ck(k,h):
    assert h,k
    counts[k]+=1
# Transcribed profiles on newest-first words. The established profile identities are
# inputs to this finite algebra check, not independently established Lean semantics.
def scan(p,w):
    if not w:return True,0
    inside,k=scan(p,w[1:]);return (True,k+1) if inside and w[0]<p else (False,k)
def norm(p,k):return sum((Q(1,p)**(2*j) for j in range(k)),Q(0))
def inputp(p,w):return (1-Q(1,p)**scan(p,w)[1])/p
def pot(p,q,w):return inputp(p,w)+Q(p-1,p*(q-1))*Q(1,q)**len(w)
def edge(p,q,w,c,k):
    if c>=q or any(j>=q for j in w):return Q(0)
    return norm(p,k)*(pot(p,q,w)-pot(p,q,(c,)+w))
def limit(p,w,c,k):return norm(p,k)*(inputp(p,w)-inputp(p,(c,)+w))
rng=Random(351)
for p in range(2,10):
 for k in range(1,5):
  C=norm(p,k)*Q(p-1,p)
  for n in range(10):
   for depth in (1,2,4,8):
    q=p+n;w=(q,)*depth
    v=edge(p,q+1,w,q,k)
    ck('pivot nonzero',v==C*Q(1,q+1)**(depth+1) and v>0)
    ck('limit exit',limit(p,w,q,k)==0)
    for j in range(n+1):ck('whole lower branch omitted',edge(p,p+j,w,q,k)==0)
    ck('pure limit',limit(p,(0,)*depth,0,k)==-C*Q(1,p)**(depth+1))
    r=Q(rng.randint(-9,9),rng.randint(1,7));a=Q(rng.randint(-9,9),rng.randint(1,7))
    # a stands for λ_n a_n; no floating-point square root or normalization.
    ck('pivot coefficient recovery',(a*v-r*v)/v==a-r)
   for j in range(12):
    z=edge(p,p+j,(),p+n,k)-edge(p,p+j,(),p+n+1,k)
    ck('root probe',z==(C/Q(p+j) if j==n+1 else 0))
  for N in (0,1,2,5,12,25,60):
   qs=range(p,p+N);s=sum((Q(q-1,4*q*(q+1)**2) for q in qs),Q(0))
   t=sum((Q(1,j*j) for j in range(p+1,p+N+1)),Q(0))
   ck('partial fraction sum',s==(2*t-Q(1,p)+Q(1,p+N))/4)
   for M in (N,N+1,N+10):
    rem=sum((Q(q-1,4*q*(q+1)**2) for q in range(p+N,p+M)),Q(0))
    ck('tail bound',0<=rem<=Q(1,4*(p+N)))
for k,v in sorted(counts.items()):print(k,v,'PASS')
print(sum(counts.values()),'PASS (exact finite transcription/model checks; not Lean semantics or universal proof)')
