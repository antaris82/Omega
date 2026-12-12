from fractions import Fraction as F
from itertools import product, combinations
from math import isqrt, sqrt, acos, pi, sin, cos
from random import Random

exact = numerical = 0

def ck(x):
    global exact
    assert x
    exact += 1

def nc(x):
    global numerical
    assert x
    numerical += 1

def dot(u,v): return sum((a*b for a,b in zip(u,v)), F(0))
def add(u,v): return tuple(a+b for a,b in zip(u,v))
def sub(u,v): return tuple(a-b for a,b in zip(u,v))
def scl(a,u): return tuple(a*b for b in u)
def det(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def mm(A,B): return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v): return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def tr(A): return tuple(zip(*A))
def inv(A):
    d=det(A); assert d
    return ((A[1][1]/d,-A[0][1]/d),(-A[1][0]/d,A[0][0]/d))
I=((F(1),F(0)),(F(0),F(1)))
def root(q):
    n,d=isqrt(q.numerator),isqrt(q.denominator)
    assert n*n==q.numerator and d*d==q.denominator
    return F(n,d)
def weight(b): return F(b,b+1)
def G(a,m): return ((a,a*m),(a*m,m))
def lr(a,z,m):
    k=root(a*(1-a*m)/(z*(1-z*m)))
    return ((k,F(0)),(a-z*k,F(1)))
def rr(a,m,n):
    k=root(m*(1-a*m)/(n*(1-a*n)))
    return ((F(1),m-n*k),(F(0),k))

# A direct finite edge-coordinate model. It computes normalized residual transport
# by inner products, independently of the triangular coordinate formula.
def modes(B,C):
    size=1+B+C
    e=tuple(F(i==0) for i in range(size))
    def mode(sign):
        s=tuple(F(sign.get(i,0)) for i in range(size))
        return sub(e,scl(dot(e,s)/dot(s,s),s))
    def left(b): return mode({0:1,1:-1,**{i:1 for i in range(2,b+1)}})
    def right(c): return mode({0:-1,**{i:1 for i in range(B+1,B+c+1)}})
    return left,right

def transfer(U,A,B,D):
    X=sub(A,scl(dot(A,B)/dot(B,B),B))
    Y=sub(D,scl(dot(D,B)/dot(B,B),B))
    k=root(dot(X,X)/dot(Y,Y))
    return add(scl(dot(U,B)/dot(B,B),B),scl(k*dot(U,X)/dot(X,X),Y))

for b,B,c,C in [(1,6,1,25),(5,49,5,49)]:
    L,R=modes(B,C); A,A1=L(b),L(B); M,M1=R(c),R(C)
    a,z,m,n=map(weight,(b,B,c,C))
    L0,L1,R0,R1=lr(a,z,m),lr(a,z,n),rr(a,m,n),rr(z,m,n)
    for T,g,h in [(L0,G(a,m),G(z,m)),(R0,G(a,m),G(a,n)),(L1,G(a,n),G(z,n)),(R1,G(z,m),G(z,n))]:
        ck(det(T)>0); ck(mm(mm(tr(T),h),T)==g); ck(mm(T,inv(T))==I); ck(mm(inv(T),T)==I)
    LR,RL=mm(R1,L0),mm(L1,R0)
    H=mm(inv(RL),LR)
    ck(H!=I);ck(det(H)==1);ck(mm(mm(tr(H),G(a,m)),H)==G(a,m));ck(mm(H,inv(H))==I)
    for x,y in product(map(F,range(-2,3)),repeat=2):
        U=add(scl(x,A),scl(y,M))
        first=transfer(transfer(U,A,M,A1),M,A1,M1)
        second=transfer(transfer(U,M,A,M1),A,M1,A1)
        X,Y=mv(LR,(x,y));X2,Y2=mv(RL,(x,y))
        ck(first==add(scl(X,A1),scl(Y,M1)))
        ck(second==add(scl(X2,A1),scl(Y2,M1)))
        back=transfer(transfer(first,A1,M1,A),M1,A,M)
        X,Y=mv(H,(x,y));ck(back==add(scl(X,A),scl(Y,M)))
    d=H[0][0]+H[1][1]
    ck(d.denominator>1)
    # Exact trace recurrence for 16 powers. Infinite order follows separately from
    # the denominator induction in the mathematical report, not from sampling.
    t0,t1=F(2),d
    P=H
    for j in range(1,17):
        ck(P[0][0]+P[1][1]==t1)
        ck(t1.denominator==d.denominator**j)
        ck(t1!=2)
        t0,t1=t1,d*t1-t0
        P=mm(P,H)
    print('rational rectangle',b,B,c,C,'trace',d,'det',det(H))

# Rotation coordinate algebra with rational points on the unit circle.
def rot(q):
    a,b=q;return ((a,-b),(b,a))
def unit(t): return ((1-t*t)/(1+t*t),2*t/(1+t*t))
pts=[unit(F(j,7)) for j in range(-7,8)]
for q,r in product(pts,repeat=2):
    a,b=q;c,d=r
    s=(a*c-b*d,b*c+a*d)
    ck(dot(q,q)==dot(r,r)==dot(s,s)==1)
    ck(mm(rot(q),rot(r))==rot(s))
    ck(mm(rot(q),rot(r))==mm(rot(r),rot(q)))
    ck(mm(rot(q),rot((a,-b)))==I)
    for x,y in [(F(1),F(0)),(F(0),F(1)),(F(3,5),F(-7,3))]:
        u=mv(rot(q),(x,y));ck(dot(u,u)==x*x+y*y)

# Independent floating-point comparison of raw coordinate polar transport and
# normalized angle increments. These are numerical tests only.
def theta(b,c): return acos(sqrt(b*c/((b+1)*(c+1))))
def left(a,z,m):
    k=sqrt(a*(1-a*m)/(z*(1-z*m)));return ((k,0.0),(a-z*k,1.0))
def right(a,m,n):
    k=sqrt(m*(1-a*m)/(n*(1-a*n)));return ((1.0,m-n*k),(0.0,k))
def frame(b,c):
    a=b/(b+1);m=c/(c+1)
    # raw coordinates -> orthonormal coordinates with first direction A
    return ((sqrt(a),m*sqrt(a)),(0.0,sqrt(m*(1-a*m))))

def step(b,c,B,C):
    a,z,m,n=b/(b+1),B/(B+1),c/(c+1),C/(C+1)
    return left(a,z,m) if c==C else right(a,m,n)

def close(A,B,tol=1e-10): return max(abs(A[i][j]-B[i][j]) for i in range(2) for j in range(2))<tol

def rotation(t): return ((cos(t),-sin(t)),(sin(t),cos(t)))

def delta(b,c): return theta(b,1)+theta(1,c)-theta(1,1)-theta(b,c)

def trial(vertices):
    P=I; ang=0.;gen=0.
    for (b,c),(B,C) in zip(vertices,vertices[1:]):
        assert b==B or c==C
        T=step(b,c,B,C)
        P=mm(T,P)
        if c==C:
            ang+=theta(B,c)-theta(b,c)
            gen+=delta(b,c)-delta(B,c)
    b,c=vertices[0];B,C=vertices[-1]
    actual=mm(mm(frame(B,C),P),inv(frame(b,c)))
    nc(close(actual,rotation(ang)))
    if (b,c)==(B,C):
        nc(abs(ang-gen)<1e-10)
        nc(abs(det(actual)-1)<1e-10)

for (b,B),(c,C) in product(combinations(range(1,9),2),repeat=2):
    trial([(b,c),(B,c),(B,C),(b,C),(b,c)])
    # mixed derivative strictly negative: this orientation gives positive angle
    nc(theta(B,c)+theta(b,C)-theta(b,c)-theta(B,C)>0)
rng=Random(173)
for _ in range(240):
    b,c=rng.randint(1,20),rng.randint(1,20);v=[(b,c)]
    for _ in range(18):
        B,C=v[-1]
        v.append((rng.randint(1,20),C) if rng.randrange(2)==0 else (B,rng.randint(1,20)))
    v.extend([(b,v[-1][1]),(b,c)])
    trial(v)
print('R173 model PASS',exact,'exact rational assertions;',numerical,'floating-point assertions; 2 rational rectangles, 784 general rectangles, 240 closed walks')
