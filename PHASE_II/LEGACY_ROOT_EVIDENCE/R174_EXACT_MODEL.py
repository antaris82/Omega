from fractions import Fraction as F
from itertools import product
from math import sqrt

exact = numerical = 0

def ck(x):
    global exact
    assert x
    exact += 1

def nc(x):
    global numerical
    assert x
    numerical += 1

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def scale(a,v): return tuple(a*x for x in v)
def add(v,w): return tuple(x+y for x,y in zip(v,w))
def sub(v,w): return add(v,scale(-1,w))
def unit(n,i): return tuple(F(k==i) for k in range(n))
def trans(M): return tuple(zip(*M))
def mm(A,B): return tuple(tuple(dot(row,col) for col in trans(B)) for row in A)
def madd(A,B): return tuple(add(a,b) for a,b in zip(A,B))
def msub(A,B): return tuple(sub(a,b) for a,b in zip(A,B))
def mv(M,v): return tuple(dot(row,v) for row in M)
def ident(n): return tuple(unit(n,i) for i in range(n))
def matcols(cols): return trans(tuple(cols))

def model(b,c,d,B=None,C=None,D=None):
    B,C,D=B or b,C or c,D or d
    # coordinate 0 is incoming to v, 1 is e, 2 is f; other edges distinct
    N=B+C+D+1
    l=[0,1]+list(range(3,B+2))
    m=[1,2]+list(range(B+2,B+C+1))
    r=[2]+list(range(B+C+1,N))
    def mode(Fs,edge):
        ns=tuple(F(-1 if i==Fs[0] else 1 if i in Fs else 0) for i in range(N))
        return sub(unit(N,edge),scale(ns[edge]/len(Fs),ns))
    return mode(l[:b+1],1),mode(m[:c+1],1),mode(m[:c+1],2),mode(r[:d+1],2)

for b,c,d in product(range(1,8),range(2,8),range(1,8)):
    A,B,C,D=model(b,c,d)
    a,m,z=F(b,b+1),F(c,c+1),F(d,d+1)
    h=F(1,c+1)
    X,Y=sub(A,scale(a,B)),sub(D,scale(z,C))
    ck(dot(B,B)==dot(C,C)==m)
    ck(dot(X,X)==a*(1-a*m) and dot(Y,Y)==z*(1-m*z))
    ck(dot(B,X)==dot(C,Y)==0)
    ck(dot(B,C)==h and dot(B,Y)==dot(X,C)==0 and dot(X,Y)==-a*h*z)
    # Orthogonal complement test vector before normalization: C,D plane fixed.
    W=sub(B,scale(h/m,C))
    ck(dot(W,C)==dot(W,Y)==dot(W,X)==0)
    ck(dot(W,B)==m-h*h/m>0)
    ck(h/m==F(1,c) and (h/m)**2!=1)

A,B,C,D=model(2,3,2)
U,W=A,sub(A,scale(F(4,3),B))
V,Z=C,sub(C,scale(F(3,2),D))
G=tuple(tuple(dot(u,v) for v in (U,W,V,Z)) for u in (U,W,V,Z))
ck(G==((F(2,3),F(0),F(1,6),F(1,6)),(F(0),F(2,3),F(-1,6),F(1,6)),(F(1,6),F(-1,6),F(3,4),F(0)),(F(1,6),F(1,6),F(0),F(3,4))))
N=len(U)

def ambient(A,B,q):
    a,b=q
    w=dot(A,A)
    def act(x):
        s,t=dot(x,A)/w,dot(x,B)/w
        return add(x,add(scale((a-1)*s-b*t,A),scale(b*s+(a-1)*t,B)))
    return matcols(act(e) for e in ident(N))
qs=[(F(-1),F(0)),(F(0),F(1)),(F(3,5),F(4,5)),(F(5,13),F(-12,13))]
for q,k in product(qs,repeat=2):
    R,S=ambient(U,W,q),ambient(V,Z,k)
    ck(mm(trans(R),R)==ident(N))
    ck(mm(trans(S),S)==ident(N))
    ck(mm(R,ambient(U,W,(q[0],-q[1])))==ident(N))
    ck(mm(S,ambient(V,Z,(k[0],-k[1])))==ident(N))
    ck(mm(R,S)!=mm(S,R))

# Lie algebra on the actual four-generator span, non-orthogonal Gram coordinates.
J=((F(0),F(-1),F(0),F(0)),(F(1),F(0),F(0),F(0)),(F(0),F(0),F(0),F(-1)),(F(0),F(0),F(1),F(0)))
PE=tuple(tuple(G[i][j]/G[i][i] if i<2 else F(0) for j in range(4)) for i in range(4))
PF=tuple(tuple(G[i][j]/G[i][i] if i>=2 else F(0) for j in range(4)) for i in range(4))
ck(mm(trans(J),mm(G,J))==G)
ck(mm(PE,J)==mm(J,PE) and mm(PF,J)==mm(J,PF))
def br(A,B): return msub(mm(A,B),mm(B,A))
L,M=mm(J,PE),mm(J,PF)
K=br(L,M); H=br(L,K)

def rank(rows):
    rows=[list(r) for r in rows]; n=0
    for j in range(len(rows[0])):
        i=next((i for i in range(n,len(rows)) if rows[i][j]),None)
        if i is None: continue
        rows[n],rows[i]=rows[i],rows[n]
        v=rows[n][j]; rows[n]=[x/v for x in rows[n]]
        for i in range(n+1,len(rows)):
            v=rows[i][j]; rows[i]=[x-v*y for x,y in zip(rows[i],rows[n])]
        n+=1
        if n==len(rows):break
    return n
ck(rank(G)==4)
ck(rank([sum(M,()) for M in (L,M,K,H)])==4)
for Z0 in (L,M,K,H):
    ck(mm(J,Z0)==mm(Z0,J))
    ck(madd(mm(trans(Z0),G),mm(G,Z0))==tuple((F(0),)*4 for _ in range(4)))

# Independent actual rectangle calculation on a finite common edge carrier,
# with the 2x2 polar factor extracted from the cross-Gram matrix.
def ortho(A,B):
    a=scale(1/sqrt(float(dot(A,A))),A)
    X=sub(B,scale(dot(B,a),a))
    return (a,scale(1/sqrt(float(dot(X,X))),X))
def polar(X,Y):
    M=tuple(tuple(dot(y,x) for x in X) for y in Y)
    a,b=M[0];c,d=M[1]
    s,t=a+d,c-b
    z=sqrt(s*s+t*t)
    assert z>0
    return ((s/z,-t/z),(t/z,s/z))
def path(frames):
    H=ident(2)
    for X,Y in zip(frames,frames[1:]):H=mm(polar(X,Y),H)
    return H
def lift(E,H):
    U,V=E;n=len(U)
    def op(x):
        a,b=dot(x,U),dot(x,V);s,t=mv(H,(a,b))
        return add(x,add(scale(s-a,U),scale(t-b,V)))
    return matcols(op(e) for e in ident(n))
for b,c,d in product(range(2,5),repeat=3):
    def E(i,j):
        A,B,_,_=model(i,j,d,b+1,c+1,d+1)
        return ortho(A,B)
    def Fp(j,k):
        _,_,C,D=model(b,j,k,b+1,c+1,d+1)
        return ortho(C,D)
    e0,f0=E(b,c),Fp(c,d)
    HE=path([e0,E(b+1,c),E(b+1,c+1),E(b,c+1),e0])
    HF=path([f0,Fp(c+1,d),Fp(c+1,d+1),Fp(c,d+1),f0])
    R,S=lift(e0,HE),lift(f0,HF)
    nc(abs(HE[0][1])>1e-9 and abs(HF[0][1])>1e-9)
    nc(max(abs(x) for row in msub(mm(trans(R),R),ident(len(R))) for x in row)<1e-12)
    nc(max(abs(x) for row in msub(mm(trans(S),S),ident(len(S))) for x in row)<1e-12)
    nc(max(abs(x) for row in msub(mm(R,S),mm(S,R)) for x in row)>1e-10)
print('R174 EXACT PASS',exact,'assertions; NUMERICAL PASS',numerical,'assertions')
