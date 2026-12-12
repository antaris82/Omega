from fractions import Fraction as F
from random import Random
from itertools import product
r=Random(60);n=8;count=0
def ck(v):
 global count
 assert v;count+=1
def E(a,b):return sum(x*y for x,y in zip(a,b))
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def T(a):return (F(0),F(0))+a[:-2]
def S(a):return a[2:]+(F(0),F(0))
def D(a):return sub(a,T(S(a)))
def G(a):return (F(3,5)*a[0]-F(4,5)*a[2],a[1],F(4,5)*a[0]+F(3,5)*a[2])+a[3:]
def I(a):return (F(3,5)*a[0]+F(4,5)*a[2],a[1],-F(4,5)*a[0]+F(3,5)*a[2])+a[3:]
def Dt(a):return sub(a,G(T(I(G(S(I(a)))))))
def vec():return tuple(F(r.randint(-8,8),r.randint(1,9)) for _ in range(n))
for _ in range(500):
 # finite support model: zero tail ensures two shifts have no truncation loss
 a=vec()[:-4]+(F(0),)*4;b=vec()[:-4]+(F(0),)*4
 ck(S(T(a))==a);ck(E(T(a),T(b))==E(a,b));ck(E(T(a),b)==E(a,S(b)))
 ck(sub(a,T(T(S(S(a)))))==add(D(a),T(D(S(a)))))
 ck(E(D(a),T(D(S(b))))==0);ck(Dt(G(a))==G(D(a)))
 ck(E(G(a),G(b))-2*E(G(a),Dt(G(b)))==E(a,b)-2*E(a,D(b)))
for q,s,N in product(range(2,10),range(2,8),range(1,12)):
 c=F(q-1)**(1-s);r0=F(q)**(1-s);p=sum(c*r0**i for i in range(N))
 ck(p==c*(1-r0**N)/(1-r0));ck(c*r0**N/(1-r0)<=F(2,q**N)<=F(2,2**N))
for q in range(2,9):
 x=[F(i+1,q+1) for i in range(q*q)];m=[sum(x[j*q:(j+1)*q])/q for j in range(q)]
 L=[x[i]-F(q,q+1)*m[i//q] for i in range(q*q)]
 ck(sum(x[i]*L[i] for i in range(q*q))==sum(a*a for a in x)-sum((q*a)**2/F(q+1) for a in m))
 ck(all(sum(L[j*q:(j+1)*q])==q*m[j]/(q+1) for j in range(q)))
for k in range(1,40):ck(F(3,2)*F(1,2**(k+1))+3*F(1,2**(2*k+3))<=F(1,2**k))
print('PASS exact finite-support shift/covariance, finite spectral sums, Kron and N6 scalar budgets:',count)
