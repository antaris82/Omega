from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(30008)
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(r,a):return tuple(r*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def J(a):return tuple(y for i in range(0,len(a),2) for y in (-a[i+1],a[i]))
def K(a):return tuple(x if i%2==0 else -x for i,x in enumerate(a))
def H(a,b):return dot(a,b),dot(J(a),b)
def cmul(a,b):return a[0]*b[0]-a[1]*b[1],a[1]*b[0]+a[0]*b[1]
def vec(d):return tuple(Q(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(d))
for m in range(1,9):
    d=2*m
    for _ in range(30):
        a,b=vec(d),vec(d);r,s=vec(2)
        check(J(J(a))==scale(-1,a));check(K(K(a))==a);check(J(K(a))==scale(-1,K(J(a))))
        check(J(add(a,b))==add(J(a),J(b)));check(K(scale(r,a))==scale(r,K(a)))
        check(dot(J(a),J(b))==dot(a,b));check(dot(K(a),K(b))==dot(a,b))
        check(dot(J(a),b)==-dot(a,J(b)));check(H(b,a)==(H(a,b)[0],-H(a,b)[1]))
        check(H(a,add(scale(r,b),scale(s,J(b))))==cmul((r,s),H(a,b)))
        check(H(K(a),K(b))==(H(a,b)[0],-H(a,b)[1]));check(H(a,a)==(dot(a,a),0))
        check(dot(add(a,b),add(a,b))<=2*(dot(a,a)+dot(b,b)))
        for n in range(m):
            at=a[2*n:];bt=b[2*n:];dt=add(at,bt)
            check(dot(dt,dt)<=2*dot(at,at)+2*dot(bt,bt))
            check(dot(J(a)[2*n:],J(a)[2*n:])==dot(at,at))
            check(dot(K(a)[2*n:],K(a)[2*n:])==dot(at,at))
            check(dot(scale(r,at),scale(r,at))==r*r*dot(at,at))
        for n in range(d+1):
            for k in range(n,d+1):
                def T(z):return tuple(-v if n<=i<k else v for i,v in enumerate(z))
                comm=add(J(T(a)),scale(-1,T(J(a))))
                crossed=[i for i in range(0,d,2) if (n<=i<k)!=(n<=i+1<k)]
                check(dot(comm,comm)==4*sum(a[i]**2+a[i+1]**2 for i in crossed))
        a0,b0,c0,d0=vec(4)
        A=a0+c0;B=-b0+d0;C=b0+d0;D=a0-c0
        check(A*D-B*C==a0*a0+b0*b0-c0*c0-d0*d0)
        # Orthogonal truncation of arbitrary x, best approximation by supported y.
        for n in range(d+1):
            p=a[:n]+(Q(0),)*(d-n);y=b[:n]+(Q(0),)*(d-n)
            res=add(a,scale(-1,p));dy=add(p,scale(-1,y));err=add(a,scale(-1,y))
            check(dot(res,dy)==0);check(dot(err,err)==dot(res,res)+dot(dy,dy))
# finite rank truncations of J do not approximate J in operator norm
for n in range(1,20):
    a=(Q(0),)*(2*n)+(Q(1),Q(0));check(dot(J(a),J(a))==1 and all(v==0 for v in J(a)[:2*n]))
# exact endpoint energy of the arity limit, residual and properness
for p in range(2,7):
    for k in range(1,8):
        N=sum(Q(1,p**(2*i)) for i in range(k)); A=N*Q(p-1,p*p)
        check(A==Q(1-Q(1,p**(2*k)),p+1));check(0<A<1);check(N*(1-A)>0)
print(f'PASS {checks} exact assertions; finite algebraic models, not Lean kernel tests')
