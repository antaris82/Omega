from fractions import Fraction as F
from itertools import product
import math

def lam(p,q,k): return F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
# finite search is only a countercheck of the symbolic classification
cnt=0; reson=[]
for p in range(2,33):
    for q in range(p+1,129):
        for k in range(1,13):
            v=lam(p,q,k); assert 0<v<F(1,3)
            if 4*v-2 in (-1,0,1): reson.append((p,q,k,v))
            cnt+=1
assert reson==[(2,6,2,F(1,4))]
print('PASS exact nested-angle grid',cnt,'unique resonance',reson)
# rational trace recurrence, exact denominator certificate and explicit approximants
c=F(-11,16); prev,cur=F(1),c; data={0:prev,1:cur}
for n in range(2,345):
    prev,cur=cur,2*c*cur-prev; data[n]=cur
    assert cur.denominator==2*8**n
assert data[58]<0 and data[344]<0
for n in (58,344):
    a=data[n]; leak=1-a*a; normerr=2*(1+a)
    plus=((2+3*a)/5)**2; minus=((6-a)/5)**2
    assert leak<F(17,1000)**2 and normerr<F(17,1000)**2
    assert abs(plus-F(1,25))<F(1,1000) and abs(minus-F(49,25))<F(1,1000)
    print('PASS exact ternary certificate k=',n,'leak norm',math.sqrt(float(leak)),'operator error',math.sqrt(float(normerr)),'scores',float(plus),float(minus))
# verify rational rotation representative preserving diag(1,lambda(1-lambda))
# rotation using coordinates bright b and transverse (Q-lambda)b, no square roots
for l in (F(5,32),F(1,4),F(1,2),F(3,4)):
    g=l*(1-l); t=2*l-1
    U=((t,2*g),(-2,t)); I=((F(1),F(0)),(F(0),F(1)))
    def mul(a,b):return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
    M=I
    for n in range(1,13):
        M=mul(U,M); assert M[0][0]**2+g*M[1][0]**2==1
        if l==F(1,4): assert (M[1][0]==0)==(n%3==0)
    if l==F(1,4): assert mul(mul(U,U),U)==I
print('PASS 48 rotation metric and senary return checks')
# rational orthogonal projector pairs with angle approaching zero: complement frame instability
for n in range(1,65):
    t=F(1,2**n); co=(1-t*t)/(1+t*t); si=2*t/(1+t*t)
    assert co*co+si*si==1
    assert 0<si*si<4*t*t
print('PASS 64 exact near-parallel complement counterexamples')
