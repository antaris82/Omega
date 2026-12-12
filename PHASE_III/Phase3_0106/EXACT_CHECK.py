from fractions import Fraction as F
from itertools import product
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def form(d):
    q=len(d); return -sum(x*x for x in d)+F(q+2,q*(q+1))*sum(d)**2
for q in range(2,81):
    for a,b in product(range(-3,4),repeat=2):
        d=[F(a)]*(q-1)+[F(b)]; m=sum(d)/q
        check(form(d)==F(q,q+1)*m*m-sum((x-m)**2 for x in d))
    check(form([F(1)]*q)==F(q,q+1))
    check(form([F(1),F(-1)]+[F(0)]*(q-2))==-2)
for n in range(1,151):
    d=[F(1,n)]*n
    check(sum(d)==1 and sum(x*x for x in d)==F(1,n))
    check(-sum(x*x for x in d)+F(3,10)*sum(d)**2==F(3,10)-F(1,n))
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return list(map(list,zip(*A)))
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def power(A,n):
    B=eye(len(A))
    while n:
        if n%2:B=mul(B,A)
        A=mul(A,A);n//=2
    return B
def refl(A):return [[2*x-F(i==j) for j,x in enumerate(row)] for i,row in enumerate(A)]
G=[F(1),F(1),F(27,4)];v=[F(1,2),F(1),F(1)]
P=[[F(i==j and i<2) for j in range(3)] for i in range(3)]
Q=[[v[i]*v[j]*G[j]/8 for j in range(3)] for i in range(3)]
D=[[F((1 if i==0 else -1) if i==j else 0) for j in range(3)] for i in range(3)]
U=power(mul(refl(P),refl(Q)),2); V=mul(mul(D,U),D)
check(mul(Q,Q)==Q);check(sum(v[i]**2*G[i] for i in range(2))/8==F(5,32))
check(sum(U[i][i] for i in range(3))==1+2*F(-7,128))
for A in (refl(P),refl(Q),U,V,D):
    for i,j in product(range(3),repeat=2):check(sum(G[k]*A[k][i]*A[k][j] for k in range(3))==G[i]*F(i==j))
T=[[F(0),F(-1),F(0)],[F(1),F(0),F(0)],[F(0),F(0),F(1)]]
W=mul(mul(power(U,15),power(V,18)),power(U,44))
err=sum(G[i]/G[j]*(W[i][j]-T[i][j])**2 for i,j in product(range(3),repeat=2))
check(err<F(1,1000));print('314-reflection word squared weighted Hilbert-Schmidt error:',float(err),'exact bound < 1/1000')
for j in range(-100,101):
    k=j+1 if j%2==0 else j-1
    l=k+1 if k%2 else k-1
    check(l==j+(2 if j%2==0 else -2))
print('PASS',checks,'exact rational assertions')
