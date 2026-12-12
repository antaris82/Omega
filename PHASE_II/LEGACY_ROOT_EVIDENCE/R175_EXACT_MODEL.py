from fractions import Fraction as Q
from itertools import product
from collections import Counter
import sympy as sp

checks=0

def ck(test):
    global checks
    assert test
    checks+=1

def mm(A,B):
    return [[sum((x*y for x,y in zip(row,col)),Q(0)) for col in zip(*B)] for row in A]

def sub(A,B): return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]
def br(A,B): return sub(mm(A,B),mm(B,A))
def flat(A): return [x for row in A for x in row]
def dot(a,b): return sum((x*y for x,y in zip(a,b)),Q(0))
def vsub(a,b,s): return [x-s*y for x,y in zip(a,b)]

def rank_adder():
    piv={}
    def add(A):
        v=flat(A)
        for k,w in sorted(piv.items()):
            if v[k]: v=[x-v[k]*y for x,y in zip(v,w)]
        k=next((i for i,x in enumerate(v) if x),None)
        if k is None: return False
        q=v[k];piv[k]=[x/q for x in v];return True
    return add

def lie_rank(X,Y):
    add=rank_adder(); basis=[]
    for A in (X,Y):
        if add(A):basis.append(A)
    i=0
    while i<len(basis):
        for j in range(i):
            A=br(basis[i],basis[j])
            if add(A):basis.append(A)
        i+=1
    return len(basis)

def projected(n,edges,incoming,e):
    s=[Q(0)]*n
    for i in edges:s[i]=Q(-1 if i==incoming else 1)
    v=[Q(1 if i==e else 0) for i in range(n)]
    return vsub(v,s,s[e]/len(edges))

def gram(V):return [[dot(a,b) for b in V] for a in V]

def invmat(M):return [[Q(x) for x in row] for row in sp.Matrix(M).inv().tolist()]

def edge_case(b,c,d):
    # primitive e=0,f=1; all other incident edges distinct.
    e,f=0,1;left=[2,e]+list(range(3,3+b-1));k=3+b-1
    mid=[e,f]+list(range(k,k+c-1));k+=c-1
    right=[f]+list(range(k,k+d));N=k+d
    A=projected(N,left,2,e);B=projected(N,mid,e,e)
    C=projected(N,mid,e,f);D=projected(N,right,f,f)
    a,m,z,h=Q(b,b+1),Q(c,c+1),Q(d,d+1),Q(1,c+1)
    X=vsub(A,B,a);Y=vsub(D,C,z)
    u,v=a*(1-a*m),z*(1-m*z);k=a*h*z
    G=gram([B,X,C,Y]);ck(G==[[m,0,h,0],[0,u,0,-k],[h,0,m,0],[0,-k,0,v]])
    ck(u*v-k*k==a*z*((1-a)*(1-z)+(1-m)*(a*(1-z)+z*(1-a))))
    ck(u*v-k*k>0)
    r2=h*h/(m*m);t2=k*k/(u*v)
    ck((r2==t2)==(a*m+m*z==1));ck(0<t2<1)
    ck((r2==1)==(c==1))
    if c==1:
        ck(B==C);V=[B,X,Y];want=3
    else:
        ck(0<r2<1);V=[B,X,C,Y];want=4 if r2==t2 else 6
    G=gram(V);Gi=invmat(G)
    # Direct wedge on full primitive edge coordinates, then coordinate extraction.
    def wedge(P,Qv):
        def apply(v):return [dot(v,Qv)*x-dot(v,P)*y for x,y in zip(P,Qv)]
        return mm(Gi,[[dot(a,apply(b)) for b in V] for a in V])
    L,R=wedge(B,X),wedge(C,Y)
    for Z in (L,R):
        ck(mm(list(map(list,zip(*Z))),G)==[[-x for x in row] for row in mm(G,Z)])
    ck(lie_rank(L,R)==want)
    return want

hist=Counter(edge_case(*triple) for triple in product(range(1,8),repeat=3))
ck(hist=={3:49,4:10,6:284})

# Independent symbolic verification of the actual 4x4 bracket/left-right quaternion bridge.
I=sp.eye(4)
E=lambda i,j:I[:,i]*I[:,j].T-I[:,j]*I[:,i].T
basis=[E(0,1),E(0,2),E(1,2),E(0,3),E(1,3),E(2,3)]
X,U,T,W,V,Z=basis
b,c,d,a=sp.symbols('b c d a');F=a*X+b*W+c*T+d*Z
comm=lambda X,Y:sp.expand(X*Y-Y*X)
O=b*W+c*T
ck(F+comm(X,comm(X,F))==a*X+d*Z)
ck(comm(X,O)==c*U-b*V);ck(comm(Z,O)==b*U-c*V)
ck(sp.expand(b*comm(Z,O)-c*comm(X,O))==(b*b-c*c)*U)
ck(sp.expand(c*comm(Z,O)-b*comm(X,O))==(b*b-c*c)*V)
ck(comm(U,X)==T);ck(comm(X,V)==W)
# quaternion convention: negative half of left pure plus right pure action.
def qmul(x,y,sign=1):
    a,v=x[0],sp.Matrix(x[1:]);b,w=y[0],sp.Matrix(y[1:]);z=a*w+b*v+sign*v.cross(w)
    return sp.Matrix([a*b-v.dot(w),*z])
def coord(M):return [M[i,j] for i,j in [(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]]
def plus(v): a,b,c,d,e,f=v;return [0,a+f,b-e,d+c]
def minus(v):a,b,c,d,e,f=v;return [0,a-f,b+e,d-c]
bs=sp.symbols('b1:7');cs=sp.symbols('c1:7');xs=sp.Matrix(sp.symbols('x1:5'))
A=sum((b*e for b,e in zip(bs,basis)),sp.zeros(4));B=sum((b*e for b,e in zip(cs,basis)),sp.zeros(4))
ck(sp.simplify(2*A*xs+qmul(plus(bs),xs)+qmul(xs,minus(bs)))==sp.zeros(4,1))
for proj,sign in ((plus,-1),(minus,1)):
    ck(sp.simplify(qmul(proj(bs),proj(cs),sign)-qmul(proj(cs),proj(bs),sign)-2*sp.Matrix(proj(coord(comm(A,B)))))==sp.zeros(4,1))
print('R175 exact model PASS',checks,'assertions; 343 actual incident-edge models; Lie dimensions',dict(sorted(hist.items())))
