from fractions import Fraction as F
from itertools import product
checks=0
def ck(x):
 global checks
 assert x
 checks+=1
def input_profile(p,w):
 j=0
 for c in w:
  if c>=p:break
  j+=1
 return (1-F(1,p)**j)/p
def stage(p,q,k,w):
 N=sum((F(1,p)**(2*i) for i in range(k)),F(0));D=F(p-1,p*(q-1))
 return N*(input_profile(p,w)+D*(F(1,q)**len(w)-1))
for p in range(2,7):
 for k in range(0,5):
  N=sum((F(1,p)**(2*i) for i in range(k)),F(0))
  A=N*F(p-1,p*p); C=A*(p-1)
  for q in range(p,p+6):
   D=F(p-1,p*(q-1));lam=A*(1-F(p-1,q-1));ck(N*lam+N*C/(q-1)==N*A)
   for w in [(),*[(i,) for i in range(q)],*product(range(q),repeat=2)]:
    fp=N*input_profile(p,w); s=stage(p,q,k,w);ck(0<=fp-s<=N*D)
    if q==p:ck(s==0)
   # full finite layer of limit profile: p-active edges only, with all exits zero
   for h in range(4):
    u=(0,)*h;delta=N*input_profile(p,u)-N*input_profile(p,u+(0,));ck(delta==-N*F(p-1,p**(h+2)))
    ck(N*input_profile(p,u+(p,))==N*input_profile(p,u))
    e=p**(h+1)*delta**2;ck(e==N*N*F((p-1)**2,p**(h+3)))
    ck(N*A-sum((N*N*F((p-1)**2,p**(j+3)) for j in range(h+1)),F(0))==N*N*F(p-1,p**(h+3)))
   # coefficient extraction: direct sum of orthogonal increments in weighted coordinates
   weights=[N*C*F(1,(p+i-1)*(p+i)) for i in range(6)]
   if k:ck(all(x>0 for x in weights))
   for n in range(7):
    ck(sum(weights[:n],F(0))==N*A*(1-F(p-1,p+n-1)))
    for m in range(6):
     v=[F(int(i==m)) for i in range(6)];pv=[x if i<n else F(0) for i,x in enumerate(v)]
     ck(pv==(v if m<n else [F(0)]*6))
print(f'PASS {checks} exact rational assertions; finite algebra/profile models, not Lean kernel or global tree proof')
