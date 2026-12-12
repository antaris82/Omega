from fractions import Fraction as Q
from itertools import product
from collections import Counter
import sympy as sp

checks=0
def ck(x):
    global checks
    assert x
    checks+=1

def dot(a,b): return sum((x*y for x,y in zip(a,b)),Q(0))
def add(a,b): return [x+y for x,y in zip(a,b)]
def scale(a,t): return [t*x for x in a]
def sub(a,b): return add(a,scale(b,-1))
def proj(x,F,incoming):
    n=[Q(-1 if i==incoming else 1 if i in F else 0) for i in range(len(x))]
    cut=[x[i] if i in F else Q(0) for i in range(len(x))]
    return sub(cut,scale(n,dot(x,n)/len(F)))

def rank(V):
    piv={}
    for v in V:
        v=list(v)
        for j,w in sorted(piv.items()):
            if v[j]: v=sub(v,scale(w,v[j]))
        j=next((i for i,x in enumerate(v) if x),None)
        if j is not None:piv[j]=scale(v,1/v[j])
    return len(piv)

hist=Counter()
for b,c,d in product(range(1,8),repeat=3):
    F=[2,0]+list(range(3,b+2))
    k=b+2
    G=[0,1]+list(range(k,k+c-1))
    k+=c-1
    H=[1]+list(range(k,k+d))
    N=k+d
    e=[Q(i==0) for i in range(N)]
    f=[Q(i==1) for i in range(N)]
    P=lambda x:proj(x,F,2)
    M=lambda x:proj(x,G,0)
    R=lambda x:proj(x,H,1)
    A,B,C,D=P(e),M(e),M(f),R(f)
    a,m,z,h=Q(b,b+1),Q(c,c+1),Q(d,d+1),Q(1,c+1)
    modes=[A,B,C,D];zero=[Q(0)]*N
    ck([P(x) for x in modes]==[A,scale(A,m),scale(A,h),zero])
    ck([M(x) for x in modes]==[scale(B,a),B,C,scale(C,z)])
    ck([R(x) for x in modes]==[zero,scale(D,h),scale(D,m),D])
    n=rank(modes)
    ck(n==(3 if c==1 else 4))
    rs=[]
    for T,want in ((P,1),(M,1 if c==1 else 2),(R,1)):
        I=[T(x) for x in modes]; K=[sub(x,T(x)) for x in modes]
        ck(rank(I)==want);ck(rank(K)==n-want)
        ck(all(dot(x,y)==0 for x,y in product(I,K)))
        # Twist evaluated directly on image/kernel, rather than assigned signs.
        twist=lambda x,y:dot(x,sub(scale(T(y),2),y))
        ck(all(twist(x,y)==dot(x,y) for x,y in product(I,I)))
        ck(all(twist(x,y)==-dot(x,y) for x,y in product(K,K)))
        ck(all(twist(x,y)==0 for x,y in product(I,K)))
        rs.append((rank(I),rank(K)))
    hist[tuple(rs)]+=1
    X=sub(B,scale(A,m))
    L=lambda x:sub(scale(A,dot(x,X)),scale(X,dot(x,A)))
    S=lambda x:sub(scale(P(x),2),x)
    ck(L(S(A))!=S(L(A)))
    ck(dot(L(A),S(X))!=-dot(A,S(L(X))))
    u=a*(1-a*m);v=z*(1-m*z)
    r2=h*h/(m*m);t2=(a*h*z)**2/(u*v)
    ck((r2==t2)==(a*m+m*z==1))
    ck(0<t2<1)
    if c==1:ck(B==C)

# Independent symbolic check for finite ambient rotation polynomial.
x,y,a,b,v,C,S=sp.symbols('x y a b v C S')
ck(sp.expand(v-(x*a+y*b)+(C*x-S*y)*a+(S*x+C*y)*b
   -(v+(1-C)*(-(x*a+y*b))-S*(y*a-x*b)))==0)
# Oriented residual coordinate change: exact determinant.
x,y,z,w,r,s,m=sp.symbols('x y z w r s m')
ck(sp.expand((x*r-m*y*s)*(w*s)-(y*s)*(z*r-m*w*s)-r*s*(x*w-y*z))==0)
# The three-dimensional supported bivector subalgebra uses coordinates 1,2,4.
I=sp.eye(4)
E=lambda i,j:I[:,i]*I[:,j].T-I[:,j]*I[:,i].T
L,M,N=E(0,1),E(0,3),E(1,3)
ck(M*L-L*M==N)
ck(L*N-N*L==M)
ck(N*M-M*N==L)
print("R176 exact model PASS",checks,"assertions; 343 actual incident-edge models; twist signatures",dict(hist))
