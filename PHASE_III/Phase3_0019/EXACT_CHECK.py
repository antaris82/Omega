from fractions import Fraction as F
from random import Random
rng=Random(319)
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def rectangle(t,r,s): return sum(t[i][j] for i in range(r) for j in range(s))
def score(t,d,m): return sum(d[i]*d[j]*t[i][j] for i in range(m) for j in range(m))
for b in (0,1,7):
 for k in (1,3):
  p=b+2; N=sum(F(1,p**(2*i)) for i in range(k)); C=N*N*F((p-1)**2,p*p)
  for nmax in (2,4,6,10,12):
   d=[C/F((p+i-1)*(p+i)) for i in range(nmax+1)]
   B=[C/F(p+i-1) for i in range(nmax+1)]
   J=[[F(int(j==(i^1))) for j in range(nmax)] for i in range(nmax)]
   for trial in range(8):
    A=[[F(0) for j in range(nmax)] for i in range(nmax)]
    for i in range(nmax):
     for j in range(i+1,nmax):
      A[i][j]=F(rng.randint(-8,8),8*nmax); A[j][i]=-A[i][j]
    t=[[a*a for a in row] for row in A]
    if trial==0: t=J
    check(all(sum(row)<=1 for row in t))
    W=[score(t,d,m) for m in range(nmax+1)]; WJ=[score(J,d,m) for m in range(nmax+1)]
    for n in range(nmax):
     check(d[n]==B[n]-B[n+1]); check(d[n]>d[n+1]>0)
     check(W[n+1]-W[n]==2*d[n]*sum(d[j]*t[n][j] for j in range(n)))
     for m in range(n,nmax+1):
      check(0<=W[m]-W[n]<=2*d[0]*B[n]); check(W[m]<=WJ[m])
    for r in range(1,nmax):
     for s in range(1,nmax):
      h=rectangle(J,r,s)-rectangle(t,r,s)
      check(h>=0)
      check(W[nmax]-WJ[nmax]+(d[r-1]-d[r])*(d[s-1]-d[s])*h<=0)
    for r in range(nmax+1): check(rectangle(J,r,r)==r-r%2)
   signs=[rng.choice((-1,1)) for _ in range(nmax//2)]
   Z=[[F(signs[i//2]*(1 if i%2==0 else -1)) if j==(i^1) else F(0) for j in range(nmax)] for i in range(nmax)]
   check(all(Z[i][j]==-Z[j][i] for i in range(nmax) for j in range(nmax)))
   check(score([[a*a for a in row] for row in Z],d,nmax)==score(J,d,nmax))
print(f'PASS {checks} exact rational assertions; finite reference model, not Lean or global Omega')
