from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(39009)
count=0
def check(p):
    global count
    assert p
    count+=1
def E(x,y):return sum((a*b for a,b in zip(x,y)),Q(0))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(a,x):return tuple(a*v for v in x)
def sub(x,y):return add(x,scale(-1,y))
def J(x):return tuple(v for i in range(0,len(x),2) for v in (-x[i+1],x[i]))
def K(x):return tuple(v if i%2==0 else -v for i,v in enumerate(x))
def cut(x,n):return tuple(v if i<n else Q(0) for i,v in enumerate(x))
def mask(x,s):return tuple(v if t else Q(0) for v,t in zip(x,s))
def cm(z,w):a,b=z;c,d=w;return a*c-b*d,b*c+a*d
def ca(z,w):return z[0]+w[0],z[1]+w[1]
def act(z,x):return add(scale(z[0],x),scale(z[1],J(x)))
def h(x,y):return E(x,y),E(J(x),y)
def T(x,n,m):return tuple(v if (i<n)==(i<m) else -v for i,v in enumerate(x))
def cross(n,m,N):return tuple(((2*(i//2)<n)==(2*(i//2)<m))!=((2*(i//2)+1<n)==(2*(i//2)+1<m)) for i in range(N))
for pairs in range(1,9):
    N=2*pairs
    for _ in range(32):
        x=tuple(Q(rng.randrange(-7,8),rng.randrange(1,9)) for i in range(N));y=tuple(Q(rng.randrange(-7,8),rng.randrange(1,9)) for i in range(N));z,w=(tuple(Q(rng.randrange(-7,8),rng.randrange(1,9)) for i in range(2)) for _ in range(2))
        check(act((1,0),x)==x);check(act(z,act(w,x))==act(cm(z,w),x));check(act(ca(z,w),x)==add(act(z,x),act(w,x)));check(act(z,add(x,y))==add(act(z,x),act(z,y)));check(K(act(z,x))==act((z[0],-z[1]),K(x)));check(E(act(z,x),act(z,x))==(z[0]**2+z[1]**2)*E(x,x));check(h(x,act(z,y))==cm(z,h(x,y)))
        s=tuple(bool(rng.randrange(2)) for i in x);mx=mask(x,s)
        for n in range(pairs+1):
            X=cut(x,2*n);check(E(sub(J(x),cut(J(x),2*n)),sub(J(x),cut(J(x),2*n)))==E(sub(x,X),sub(x,X)));check(J(X)==cut(J(x),2*n))
            for m in range(n,pairs+1):
                d=E(cut(x,2*m),cut(x,2*m))-E(X,X);dm=E(cut(mx,2*m),cut(mx,2*m))-E(cut(mx,2*n),cut(mx,2*n));check(0<=dm<=d);check(d<=E(sub(x,X),sub(x,X)));check(E(sub(cut(x,2*m),X),sub(cut(x,2*m),X))==d)
        for n,m in product(range(N+1),repeat=2):
            c=cross(n,m,N);D=sub(J(T(x,n,m)),T(J(x),n,m));C=mask(x,c)
            check(D==scale(2,J(T(C,n,m))));check(E(D,D)==4*E(C,C));check(T(T(x,n,m),m,n)==x);check(E(T(x,n,m),T(y,n,m))==E(x,y));check(any(c)==(n!=m and (n%2!=0 or m%2!=0)))
    for n in range(pairs):
        e=tuple(Q(i==2*n) for i in range(N));check(E(sub(J(e),cut(J(e),2*n)),sub(J(e),cut(J(e),2*n)))==1)
    # Every mask commutes with diagonal cuts, not necessarily with J.
    e=tuple(Q(i==0) for i in range(N));check(J(cut(e,1))!=cut(J(e),1));check(K(J(K(e)))==scale(-1,J(e)))
for p in range(2,30):
    for k in range(1,13):
        N=sum((Q(1,p**(2*i)) for i in range(k)),Q(0));A=N*Q(p-1,p*p)
        check(0<A<1);check(A==(1-Q(1,p**(2*k)))/ (p+1));check(N*(1-A)>0)
# Counterexample: square-summable coefficients alone do not ensure that an ambient vector is represented.
x=(Q(0),Q(0),Q(1));check(E(x,x)==1 and E(cut(x,2),cut(x,2))==0)
print(f'PASS {count} exact finite rational assertions; not a Lean or infinite-model test')
