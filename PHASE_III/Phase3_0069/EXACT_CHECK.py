import sympy as S
from itertools import product
import random
R=random.Random(6901); count=0

def check(p):
 global count
 assert p
 count+=1
for n in (2,4,6,8):
 T=S.zeros(n)
 for i in range(n-1):T[i+1,i]=1
 E=S.eye(n); D=E[:,0]*E[:,0].T; Z=E[:,-1]*E[:,-1].T
 check(T.T*T==E-Z);check(T*T.T==E-D)
 check(T**2==S.Matrix(n,n,lambda i,j:int(i==j+2)))
 for signs in product((-1,1),repeat=n//2):
  J=S.zeros(n)
  for i,s in enumerate(signs):J[2*i+1,2*i]=s;J[2*i,2*i+1]=-s
  check(J**2==-E);check(J.T==-J)
  check((J*T-T*J)[0,0]==-signs[0]);
  for k in range(n//2-1):
   x=E[:,2*k];v=(J*T-T*J)*x;check((v.T*v)[0]==2)
 for i,j,k,l in product(range(min(n,4)),repeat=4):
  U=lambda i,j:E[:,i]*E[:,j].T
  check(U(i,j)*U(k,l)==(U(i,l) if j==k else S.zeros(n)))
# independent grounded Laplacian inverse, pin removes a coordinate and keeps same remaining terminals
for _ in range(8):
 n=R.randrange(4,7);L=S.zeros(n)
 for v in range(1,n):
  p=R.randrange(v);L[v,v]+=1;L[p,p]+=1;L[v,p]-=1;L[p,v]-=1
 r=R.randrange(1,n);xs=[v for v in range(1,n) if v!=r]
 G=L[1:,1:].inv();M=G.extract([v-1 for v in xs],[v-1 for v in xs]);N=L.extract(xs,xs).inv()
 u=G.extract([v-1 for v in xs],[r-1]);d=1/G[r-1,r-1];check(M-N==d*u*u.T)
 for z in [0,S.Rational(1,3),2]:
  I=S.eye(len(xs));A=(I+z*M).inv();B=(I+z*N).inv();P=(M.inv()+z*I).inv();Q=(N.inv()+z*I).inv();w=A*u;v=u.T*B
  check(P==A*M);check(Q==N*B);check(P-Q==d*w*v);check((P-Q).rank()<=1)
  for k in range(1,5):
   check(S.trace(P**k-Q**k)==d*sum((v*Q**j*P**(k-1-j)*w)[0] for j in range(k)))
# squared projection bound for finitely supported edge vectors (ancestor groups)
for b in range(2,7):
 for n in range(1,7):
  for _ in range(5):
   vals=[R.randrange(-6,7) for _ in range(12)];ids=[R.randrange(4) for _ in vals];sums=[sum(v for v,i in zip(vals,ids) if i==j) for j in range(4)]
   e=S.Rational(sum(s*s for s in sums),b**n);check(e<=S.Rational(sum(abs(v) for v in vals)**2,b**n))
# two depth rates and implicit factors
for b in range(2,12):
 for s,t in product([S.Rational(1,7),S.Rational(3,2),2],repeat=2):
  d=b-1;e=b*d;u=s+t+s*t*d;v=s+t+s*t*e
  check(u!=v);check(1/((1+s*d)*(1+t*d))==1/(1+u*d));check(1/((1+s*e)*(1+t*e))!=1/(1+u*e))
print('PASS',count,'exact rational assertions')
