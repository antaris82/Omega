from fractions import Fraction as F
from itertools import product
from random import Random
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def mat(n):return [[F(0) for _ in range(n)] for _ in range(n)]
def diag(d):return [[x if i==j else F(0) for j in range(len(d))] for i,x in enumerate(d)]
def add(a,b):return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def scale(a,s):return [[s*x for x in r] for r in a]
def tr(a):return list(map(list,zip(*a)))
def mul(a,b):return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def act(a,x):return [sum(u*v for u,v in zip(r,x)) for r in a]
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def jmat(n):
    a=mat(n)
    for i in range(0,n,2):a[i+1][i]=F(1);a[i][i+1]=F(-1)
    return a
def signed(s):
    d=diag([F(1 if i%2==0 else s[i//2]) for i in range(2*len(s))]);return mul(mul(d,jmat(len(d))),d)
def score(a,d):return sum(d[i]*d[j]*a[j][i]**2 for i in range(len(d)) for j in range(len(d)))/2
def weights(n,b,k):
    p=b+2;N=sum(F(1,p**(2*i)) for i in range(k)); C=N*N*F((p-1)**2,p*p)
    return [C/F((p+i-1)*(p+i)) for i in range(n)]
rng=Random(322)
for m in range(1,7):
    n=2*m;J=jmat(n);I=diag([F(1)]*n)
    for s in product((-1,1),repeat=m):
        A=signed(s);check(tr(A)==scale(A,-1));check(mul(A,A)==scale(I,-1));check(mul(tr(A),A)==I)
        for i in range(n):
            for j in range(n):check(A[j][i]**2==J[j][i]**2)
        for b,k in product((0,2,7),(1,3)):
            d=weights(n,b,k);check(score(A,d)==score(J,d))
        for k in range(m):check(A[2*k+1][2*k]==s[k]);check(A[2*k][2*k+1]==-s[k])
        for _ in range(3):
            x=[F(rng.randint(-9,9),5) for i in range(n)];y=[F(rng.randint(-9,9),7) for i in range(n)]
            check(dot(act(A,x),act(A,y))==dot(x,y))
            check(dot(act(A,x),y)==-dot(x,act(A,y)))
        for t in (s,tuple(-v for v in s),tuple(-v if i==0 else v for i,v in enumerate(s))):
            B=signed(t);delta=add(A,scale(B,-1));check(mul(tr(delta),delta)==diag([F((s[i//2]-t[i//2])**2) for i in range(n)]))
            for k in range(m):
                e=[F(i==2*k) for i in range(n)];z=act(delta,e);check(dot(z,z)==(0 if s[k]==t[k] else 4))
# Sign reflection commutes with masks, matrix units transform covariantly; a nonzero anchor fixes each sign.
for n in range(1,9):
    for s in product((-1,1),repeat=n):
        D=diag(s);check(mul(D,D)==diag([F(1)]*n));anchor=[F(i+1,i+2) for i in range(n)]
        check((act(D,anchor)==anchor)==all(v==1 for v in s))
        for k in range(n+1):
            P=diag([F(i<k) for i in range(n)]);check(mul(D,P)==mul(P,D))
        # entry formula for conjugation evaluated independently of matrix product
        for i in range(n):
            for j in range(n):
                M=mat(n);M[j][i]=F(1)
                check(all(s[r]*M[r][c]*s[c]==s[j]*s[i]*M[r][c] for r in range(n) for c in range(n)))
# Four-dimensional rotation of the existing J,I frame actions (no physical time interpretation).
J=jmat(4);I=mat(4);I[2][0]=1;I[0][2]=-1;I[1][3]=1;I[3][1]=-1
Id=diag([F(1)]*4)
check(mul(J,J)==scale(Id,-1));check(mul(I,I)==scale(Id,-1));check(mul(J,I)==scale(mul(I,J),-1))
for j in range(101):
    t=F(j,100);r=1-t;den=r*r+t*t;a=(r*r-t*t)/den;b=2*r*t/den
    A=add(scale(J,a),scale(I,b));check(a*a+b*b==1);check(tr(A)==scale(A,-1));check(mul(A,A)==scale(Id,-1));check(mul(tr(A),A)==Id)
    check(sum(A[i][k]**2 for i in range(2) for k in range(2))==2*a*a)
    if j in (0,100):check(A==scale(J,1 if j==0 else -1))
    else:
        check(b!=0);check(score(A,weights(4,0,2))<score(J,weights(4,0,2)))
print(f'PASS {checks} exact rational assertions; finite reference model, not Lean or global Omega')
