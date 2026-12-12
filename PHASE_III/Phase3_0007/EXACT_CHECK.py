from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(37007)
count=0
def check(x):
 global count
 assert x
 count+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def mul(k,x):return tuple(k*a for a in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def neg(x):return mul(-1,x)
def outer(a,u,x):return add(mul(dot(u,x),a),mul(-dot(a,x),u))
def J(x):return tuple(y for i in range(0,len(x),2) for y in (-x[i+1],x[i]))
def K(x):return tuple((-1)**i*a for i,a in enumerate(x))
def sample(n):return tuple(Q(rng.randrange(-4,5),rng.randrange(1,5)) for _ in range(n))
for n in range(2,9):
 for k in range(100):
  a,u,x,y=[sample(n) for _ in range(4)]
  if k%10==0:a=mul(Q(2,3),u)
  if k%10==1:u=mul(0,u)
  g=dot(a,a)*dot(u,u)-dot(a,u)**2
  s=outer(a,u,x); ss=outer(a,u,s)
  check(g>=0);check(dot(x,outer(a,u,y))==-dot(s,y));check(dot(x,ss)==-dot(s,s));check(dot(ss,ss)==g*dot(s,s));check(dot(s,s)<=g*dot(x,x))
  su=outer(a,u,u);check(dot(su,su)==g*dot(u,u))
  for i in range(n+1):
   p=x[:i]+(Q(0),)*(n-i);z=add(x,neg(p));check(dot(x,x)==dot(p,p)+dot(z,z));check(dot(p,p)<=dot(x,x))
   for j in range(i,n+1):
    p2=x[:j]+(Q(0),)*(n-j);d=add(p2,neg(p));check(dot(d,d)==dot(x[i:j],x[i:j]));check(dot(p,p2)==dot(p,p))
  if n%2==0:
   check(J(J(x))==neg(x));check(K(K(x))==x);check(J(K(x))==neg(K(J(x))));check(dot(J(x),J(y))==dot(x,y));check(dot(K(x),K(y))==dot(x,y));check(dot(J(x),x)==0)
   for i in range(0,n+1,2):check(dot(J(x)[:i],J(x)[:i])==dot(x[:i],x[:i]))
# Independent finite telescoping check of actual scalar chain formula (not an Omega kernel test).
for p in range(2,6):
 for k in range(1,6):
  N=sum(Q(1,p**(2*i)) for i in range(k)); A=N*Q(p-1,p*p); C=A*(p-1)
  for n in range(10):
   B=N*C/Q(p+n-1);check(0<B<N);check(B*(N-B)>0)
   for m in range(n,10):check(sum((N*C/Q((p+i-1)*(p+i)) for i in range(n,m)),Q(0))==B-N*C/Q(p+m-1))
print('PASS exact finite rational assertions:',count)
