from fractions import Fraction as F
from itertools import product
checks=0
def check(x):
 global checks
 assert x, checks
 checks+=1
def cap(a,b,n):
 c=0
 for j in range(1,n+1):
  if a[:j]==b[:j]:c=j
 return c
def suffix(a,b):
 while a and b:
  if a==b:return len(a)
  a,b=a[1:],b[1:]
 return 0
for q in range(2,7):
 L=4 if q<=3 else 3
 W=list(product(range(q),repeat=L))
 for a,b in product(W,repeat=2):
  for n in range(L+1):
   c=cap(a,b,n)
   check(c==suffix(a[:n][::-1],b[:n][::-1]))
   for k in range(n+1):check((k<=c)==(a[:k]==b[:k]))
   x=sum(a[i]*q**i for i in range(n));y=sum(b[i]*q**i for i in range(n))
   check((x==y)==(a[:n]==b[:n]));check(0<=x<q**n)
check(suffix((1,0,0),(1,1,0))==1)
check(suffix((1,0,0),(0,1,0))==1 and suffix((0,0,1),(0,1,0))==0)
# independent finite support samples: integer binary digits, extended by zero.
L=6;N=2**L
for m,C in [(1,F(1)),(3,F(5,3)),(7,F(3,2))]:
 B=[4*C/(m+2*k) for k in range(L+1)];d=[B[k]-B[k+1] for k in range(L)]
 def U(x,y):
  z=x^y
  return B[(z&-z).bit_length()-1] if z else F(0)
 def delta(x,y):return sum((d[k] for k in range(L) if (x^y)>>k&1),F(0))
 M=[[U(x,y) for y in range(N)] for x in range(N)]
 for x,y in product(range(N),repeat=2):
  bits=lambda a:tuple((a>>k)&1 for k in range(L));a,b=bits(x),bits(y);u=M[x][y];de=delta(x,y)
  check(u==M[y][x]);check((u==0)==(x==y));check(0<=de<=u);check(u*u<=2*C*(1+F(2,m))*de)
  for n in range(L+1):
   c=cap(a,b,n);up=B[c];low=up-B[n]
   check(0<=up-u<=B[n]);check((u<=B[n])==(a[:n]==b[:n]));check(0<=low<=u)
   for j in range(n,L+1):check(0<=up-B[cap(a,b,j)]<=B[n])
  for z in range(N):
   check(u<=max(M[x][z],M[z][y]));check(u==M[(x+z)%N][(y+z)%N])
  for z in range(1,N,2):check(u==M[x*z%N][y*z%N])
 check(delta(0,1)!=delta(1,2))
 for k in range(L):check(delta(0,2**L-2**k)==B[k]-B[L]);check(B[k]/d[k]==F(m+2*k+2,2))
print('PASS exact finite assertions:',checks)
