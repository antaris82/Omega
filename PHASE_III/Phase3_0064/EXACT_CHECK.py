from fractions import Fraction as F
from itertools import product
import random
r=random.Random(64); count=0
def check(x):
 global count
 assert x
 count+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def matvec(a,x):return [dot(row,x) for row in a]
def matmul(a,b):return [[dot(row,col) for col in zip(*b)] for row in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def outer(x,y):return [[a*b for b in y] for a in x]
def sub(a,b):return [[x-y for x,y in zip(u,v)] for u,v in zip(a,b)]
def inv(a):
 n=len(a); b=[list(row)+v for row,v in zip(a,eye(n))]
 for i in range(n):
  j=next(j for j in range(i,n) if b[j][i]); b[i],b[j]=b[j],b[i]; p=b[i][i]; b[i]=[x/p for x in b[i]]
  for j in range(n):
   if j!=i:
    p=b[j][i]; b[j]=[x-p*y for x,y in zip(b[j],b[i])]
 return [row[n:] for row in b]
for n in range(1,9):
 for _ in range(20):
  d=[F(r.randint(-8,8),3) for _ in range(n)]; e=[F(r.randint(-8,8),5) for _ in range(n)]
  mean=lambda x:sum(x)/n
  dn=[x-mean(d) for x in d]; en=[x-mean(e) for x in e]
  L=n*mean(d)*mean(e); T=dot(dn,en)
  check(dot(d,e)==L+T)
  U=[-sum(d)/(n+1)]+[x-sum(d)/(n+1) for x in d]; V=[-sum(e)/(n+1)]+[x-sum(e)/(n+1) for x in e]
  check(sum(U)==0 and sum(V)==0);check(dot(U,V)==T+L/(n+1))
  av=sum(dot(sig,d)*dot(sig,e) for sig in product((-1,1),repeat=n))/2**n
  check(av==dot(d,e)); C=(sum(d)*sum(e)-av)/n; check(2*C+(F(2,n)-1)*dot(d,e)==L-T)
  Q=[[F(1,n)]*n for _ in range(n)]; P=sub(eye(n),Q)
  check(matmul(Q,Q)==Q);check(matmul(P,P)==P);check(matmul(Q,P)==[[0]*n for _ in range(n)])
  z=F(r.randint(1,9),3); A=[[P[i][j]+z*(i==j) for j in range(n)] for i in range(n)]; B=[[F(i==j)*(1+z) for j in range(n)] for i in range(n)]
  X,Y=inv(A),inv(B);check(sum(X[i][i]-Y[i][i] for i in range(n))==1/z-1/(1+z))
for n in range(1,8):
 for _ in range(25):
  D=[[F(r.randint(-4,4)) for i in range(n)] for j in range(n)]; A=matmul(list(zip(*D)),D); A=[[x+F(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)]
  l=[F(r.randint(-3,3)) for i in range(n)]; k=F(r.randint(1,4)); X=inv(A); y=matvec(X,l); B=[[x+k*l[i]*l[j] for j,x in enumerate(row)] for i,row in enumerate(A)]; Y=inv(B); den=1+k*dot(l,y)
  check(sub(X,Y)==[[k*a*b/den for b in y] for a in y]);check(sum(X[i][i]-Y[i][i] for i in range(n))==k*dot(y,y)/den)
# exact complex arithmetic via pairs, not floating complex
mul=lambda a,b:(a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0]); conj=lambda a:(a[0],-a[1]); zero=(F(0),F(0))
def h(a,b):
 z=[mul(conj(x),y) for x,y in zip(a,b)];return tuple(map(sum,zip(*z)))
c=[(F(1),F(0)),(F(1),F(1)),(F(2),F(0)),zero,zero];shift=lambda c:[zero]+c[:-1];d=shift(c);e=shift(d);B=mul(h(c,d),mul(h(d,e),h(e,c)));check(B==(16,12));check(h(c,c)==(7,0));check(tuple(x/F(343) for x in B)==(F(16,343),F(12,343)))
for _ in range(300):
 s,t,d,e=[F(r.randint(1,9),3) for _ in range(4)];u=s+t+s*t*d
 check((1+s*d)*(1+t*d)==1+u*d)
 if d!=e:check((1+s*e)*(1+t*e)!=1+u*e)
# K2 tensor path: two components, each path, counterexample to exception only K2xK2.
for n in range(2,20):
 edges=[((a,i),(1-a,i+1)) for a in (0,1) for i in range(n-1)];check(len(edges)==2*(n-1));check(all((a+i)%2==(b+j)%2 for ((a,i),(b,j)) in edges))
# finite product moments: arithmetic identity only; not Omega carrier construction
for q in range(2,6):
 for p in range(2,5):
  for N in range(1,7):
   l=[(q-1)*q**i for i in range(N)];m=[(p-1)*p**i for i in range(N)]
   for s in (2,3,4):check(sum(F(1,(a*b)**(s-1)) for a in l for b in m)==sum(F(1,a**(s-1)) for a in l)*sum(F(1,b**(s-1)) for b in m))
print('PASS exact model checks',count)
