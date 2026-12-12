from fractions import Fraction as Q
from itertools import product
import random
r=random.Random(310);count=0

def ck(v):
    global count
    assert v, count
    count+=1

def norm(x):return sum(t*t for t in x)
def add(x,y):return [a+b for a,b in zip(x,y)]
def neg(x):return [-a for a in x]
def sub(x,y):return add(x,neg(y))
def mask(x,s):return [a if b else 0 for a,b in zip(x,s)]
def J(x):return [v for a,b in zip(x[::2],x[1::2]) for v in (-b,a)]
# Arität: Y0=0, exact energy telescoping, explicit rational tail, nonzero residual.
for p in range(2,12):
 for k in range(1,8):
  A=(1-Q(1,p**(2*k)))/(p+1);N=A*p*p/(p-1);C=A*(p-1)
  ck(0<A<1);ck(N>0);ck(N*(1-A)>0)
  s=Q(0)
  for n in range(60):
   B=N*C/(p+n-1);bn=N*C/(p+n)
   d=N*C/((p+n-1)*(p+n))
   ck(d>0);ck(B-bn==d);ck(s==N*A-B);s+=d;ck(s==N*A-bn)
# masks, projections, parity, exact commutator and norms, odd equal endpoints.
for d in range(2,18,2):
 for n,m in product(range(d+1),repeat=2):
  t=[1 if (i<n)==(i<m) else -1 for i in range(d)]
  c=[t[i//2*2]!=t[i//2*2+1] for i in range(d)]
  ck(not any(c)==(n==m or n%2==m%2==0))
  for i in range(d):ck(c[i]==((n==2*(i//2)+1)!=(m==2*(i//2)+1)))
  x=[Q(r.randint(-8,8),r.randint(1,8)) for _ in range(d)]
  T=lambda z:[a*b for a,b in zip(t,z)]
  defect=sub(J(T(x)),T(J(x)));mx=mask(x,c)
  ck(defect==[2*v for v in J(T(mx))]);ck(norm(defect)==4*norm(mx));ck(norm(defect)<=4*norm(x));ck(add(mx,mask(x,[not b for b in c]))==x)
  ck(mask(mx,c)==mx)
  if any(c):
   i=c.index(True);u=[int(j==i) for j in range(d)];ck(norm(sub(J(T(u)),T(J(u))))==4)
 # best approximation and error bounds on finite models of the presented completion argument
 for _ in range(100):
  x,y,z=([Q(r.randint(-8,8),r.randint(1,8)) for _ in range(d)] for _ in range(3));s=[bool(r.randrange(2)) for _ in range(d)]
  px,py=mask(x,s),mask(y,s)
  ck(norm(sub(x,py))==norm(sub(x,px))+norm(sub(px,py)))
  ck(norm(sub(x,px))<=norm(sub(x,py)));ck(norm(sub(x,z))<=2*norm(sub(x,y))+2*norm(sub(y,z)))
  ck(norm(x)==norm(px)+norm(sub(x,px)))
# diagonal obstruction: arbitrary diagonal entries cannot approximate J on e0.
for a in range(-20,21):ck(norm([Q(a,7),-1])>=1)
# conditional coupling lemma; actual Ω operator not constructed here.
v=[Q(1,3),Q(2,3),Q(2,3)];ck(norm(v)==1)
R=[[a*b for b in v] for a in v]
for i,j in product(range(3),repeat=2):
  M=[[R[k][l] if k==j and l==i else 0 for l in range(3)] for k in range(3)]
  ck(all(M[k][l]/R[j][i]==int(k==j and l==i) for k,l in product(range(3),repeat=2)))
print('PASS',count,'exact rational finite-model assertions; not Lean, not a proof of arbitrary sequences or actual nonnested Ω couplings')
