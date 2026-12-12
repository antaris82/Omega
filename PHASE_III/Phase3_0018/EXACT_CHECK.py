from fractions import Fraction as F
from random import Random
from math import floor
R=Random(318)
checks=0
def check(x):
 global checks
 assert x
 checks+=1
def transpose(a): return list(map(list,zip(*a)))
def mm(a,b):
 bt=transpose(b)
 return [[sum(x*y for x,y in zip(row,col)) for col in bt] for row in a]
def mv(a,v):return [sum(x*y for x,y in zip(row,v)) for row in a]
def sq(v):return sum(x*x for x in v)
def fs(a):return sum(sq(row) for row in a)
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def house(v):
 s=sq(v)
 return [[F(i==j)-2*x*y/s for j,y in enumerate(v)] for i,x in enumerate(v)]
def skew_kernel(a):
 # General rational row elimination, independent of paired-pivot algorithm.
 n=len(a); a=[row[:] for row in a]; piv=[];k=0
 for j in range(n):
  p=next((i for i in range(k,n) if a[i][j]),None)
  if p is None:continue
  a[p],a[k]=a[k],a[p]; t=a[k][j];a[k]=[x/t for x in a[k]]
  for i in range(n):
   if i!=k:
    t=a[i][j];a[i]=[x-t*y for x,y in zip(a[i],a[k])]
  piv.append(j);k+=1
  if k==n:break
 free=next(j for j in range(n) if j not in piv)
 v=[F(0)]*n;v[free]=F(1)
 for i,j in enumerate(piv):v[j]=-a[i][free]
 return v
for n in range(1,14,2):
 for trial in range(12):
  m=n+1; v=[F(R.randint(-7,7)) for _ in range(m)];v[0]=F(1)
  O=house(v);J=[[F(0) for _ in range(m)] for _ in range(m)]
  for i in range(0,m,2):J[i+1][i]=F(1);J[i][i+1]=F(-1)
  A0=mm(mm(O,J),transpose(O));A=[r[:n] for r in A0[:n]]
  check(mm(transpose(O),O)==eye(m));check(mm(transpose(A0),A0)==eye(m))
  check(all(A[i][j]==-A[j][i] for i in range(n) for j in range(n)))
  for k in (0,3,7):
   eps=F(1,2**k);B=[[F(0)]*n for _ in range(n)]
   for i in range(n):
    for j in range(i+1,n):B[i][j]=floor(A[i][j]/eps)*eps;B[j][i]=-B[i][j]
   w=skew_kernel(B);s=sq(w);check(s>0);check(mv(B,w)==[0]*n)
   check(all(abs(A[i][j]-B[i][j])<=eps for i in range(n) for j in range(n)))
   # v = w/sqrt(s); all quantities used here are rational after squaring.
   P=[[F(i==j)-w[i]*w[j]/s for j in range(n)] for i in range(n)]
   check(mm(P,P)==P);check(mv(P,w)==[0]*n);check(fs(P)==n-1)
   AP=mm(A,P);Avsq=sq(mv(A,w))/s
   check(fs(AP)+Avsq==fs(A));check(Avsq<=n*n*eps*eps)
   for j in range(n):
    check(sq([AP[i][j] for i in range(n)])<=sq([P[i][j] for i in range(n)]))
   check(fs(AP)<=n-1);check(fs(A)<=n-1+Avsq);check(fs(A)<=n-1+n*n*eps*eps)
   # Mutating normalization or dropping the deflation term must fail on nontrivial cases.
   if n>1 and Avsq:check(fs(AP)!=fs(A))
 for k in range(15):
  e=F(1,2**k);l=0
  while F(1,2**l)>=e/(n*n+1):l+=1
  el=F(1,2**l);check(n*n*el*el<=e)
# Scope: exact ordinary rational model, not CNNA arithmetic or Lean kernel.
print('PASS',checks,'exact rational assertions; rational projector model, no Lean kernel execution')
