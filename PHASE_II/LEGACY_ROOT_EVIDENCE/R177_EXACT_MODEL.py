from fractions import Fraction as F
from itertools import product
from collections import Counter
import sympy as sy

checks=0
def check(ok):
    global checks
    assert ok
    checks+=1

def zero(n,m):return [[F(0) for _ in range(m)] for _ in range(n)]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A):return list(map(list,zip(*A)))
def dot(x,y):return sum((a*b for a,b in zip(x,y) if a and b),F(0))
def mm(A,B):
    Bt=tr(B)
    return [[dot(a,b) for b in Bt] for a in A]
def add(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def neg(A):return [[-a for a in x] for x in A]
def scale(s,A):return [[s*a for a in x] for x in A]
def sub(A,B):return add(A,neg(B))
def inv(A):
    n=len(A); m=[a+b for a,b in zip(A,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if m[j][i]);m[i],m[j]=m[j],m[i]
        p=m[i][i];m[i]=[x/p for x in m[i]]
        for j in range(n):
            if j!=i and (q:=m[j][i]):m[j]=[x-q*y for x,y in zip(m[j],m[i])]
    return [a[n:] for a in m]
def br(A,B):return sub(mm(A,B),mm(B,A))
def outer(x,y):return [[a*b for b in y] for a in x]
def lie_rank(*gens):
    basis=[]; echelon=[]; n=len(gens[0]); potential=[]
    def insert(A):
        v=sum(A,[])
        for k,r in echelon:
            q=v[k]
            if q:v=[x-q*y for x,y in zip(v,r)]
        k=next((i for i,x in enumerate(v) if x),None)
        if k is None:return
        p=v[k];r=[x/p for x in v]
        echelon.append((k,r))
        B=[r[i:i+n] for i in range(0,n*n,n)]
        potential.extend(br(B,C) for C in basis)
        basis.append(B)
    for A in gens:insert(A)
    while potential and len(basis)<n*n-1:insert(potential.pop())
    return len(basis)
def model(b,c,d):
    # one primitive edge for each actual incidence; the shared edges have the
    # same coordinate in both adjacent stars; incoming direction carries -1.
    n=b+c+d+1;e=1;f=b+1
    F0=[0]+list(range(1,b+1));F1=[e]+list(range(b+1,b+c+1));F2=[f]+list(range(b+c+1,n))
    def proj(Fs,x):
        signs=[-1]+[1]*(len(Fs)-1);mu=sum((s*x[i] for s,i in zip(signs,Fs)),F(0))/len(Fs)
        y=[F(0)]*n
        for i,s in zip(Fs,signs):y[i]=x[i]-s*mu
        return y
    def unit(k):return [F(i==k) for i in range(n)]
    A=proj(F0,unit(e));B=proj(F1,unit(e));C=proj(F1,unit(f));D=proj(F2,unit(f))
    check((B==C)==(c==1)); basis=[A,B,D] if c==1 else [A,B,C,D];dim=len(basis)
    G=[[dot(x,y) for y in basis] for x in basis];Gi=inv(G)
    check(mm(G,Gi)==eye(dim));check(mm(Gi,G)==eye(dim))
    def coords(x):return [dot(row,[dot(y,x) for y in basis]) for row in Gi]
    def map_matrix(fun):return tr([coords(fun(x)) for x in basis])
    def check_action(fun,M):
        for i,x in enumerate(basis):
            y=fun(x);yt=[sum((basis[j][k]*M[j][i] for j in range(dim)),F(0)) for k in range(n)]
            check(y==yt)
    P,Q,R=[map_matrix(lambda x,Fs=Fs:proj(Fs,x)) for Fs in [F0,F1,F2]]
    for J,Fs in zip([P,Q,R],[F0,F1,F2]):
        check_action(lambda x:proj(Fs,x),J);check(mm(J,J)==J);check(mm(tr(J),G)==mm(G,J))
    # Both simple generators differ from normalized R175 rotations only by nonzero constants.
    def simple(x,y):
        return map_matrix(lambda v:[dot(v,y)*a-dot(v,x)*q for a,q in zip(x,y)])
    L,M=simple(A,B),simple(C,D)
    for T in [L,M]:check(add(mm(tr(T),G),mm(G,T))==zero(dim,dim))
    a=F(b,b+1);m=F(c,c+1);z=F(d,d+1);con=a*m+m*z==1
    ranks=[]
    for J in [P,Q,R]:
        S=sub(scale(2,J),eye(dim));Gtw=mm(G,S)
        check(mm(S,S)==eye(dim));check(tr(Gtw)==Gtw)
        X,Y=mm(S,L),mm(S,M)
        for T in [X,Y]:check(add(mm(tr(T),Gtw),mm(Gtw,T))==zero(dim,dim))
        ranks.append(lie_rank(X,Y))
    expected=[3,3,3] if c==1 else [6,4 if con else 6,6]
    check(ranks==expected)
    positive=lie_rank(L,M);check(positive==(3 if c==1 else 4 if con else 6))
    S=sub(scale(2,P),eye(dim))
    combined=lie_rank(L,M,mm(S,L),mm(S,M));check(combined==dim*dim-1)
    return (dim,positive,*ranks,combined)

# Algebraic identities independently evaluated by matrix commutators with diagonal forms.
pairs=[(0,1),(0,2),(1,2),(0,3),(1,3),(2,3)]
def bmat(v):
    M=sy.zeros(4)
    for (i,j),x in zip(pairs,v):M[i,j]=x;M[j,i]=-x
    return M
def coords(M):return sy.Matrix([M[i,j] for i,j in pairs])
def bracket(v,w,g):
    G=sy.diag(*g);A=bmat(v);B=bmat(w);return coords(A*G*B-B*G*A).applyfunc(sy.expand)
def eq(a,b):check(all(sy.expand(x-y)==0 for x,y in zip(a,b)))
V=list(sy.eye(6).columnspace());L=V[0];R=V[5];a,b,c,d,e,f=sy.symbols('a b c d e f');M=sy.Matrix([a,b,c,d,e,f]);O=sy.Matrix([0,b,c,d,e,0]);g=(1,-1,-1,-1);h=(1,-1,1,-1)
eq(bracket(L,bracket(L,M,g),g),O)
for sign in [-1,1]:
    Om=O-sign*bracket(L,O,g);x=b+sign*c;y=d+sign*e
    eq(x*Om-y*bracket(R,Om,g),(x*x+y*y)*(V[1]+sign*V[2]))
Dp=(b+c)**2+(d+e)**2;Dm=(b-c)**2+(d-e)**2
check(sy.expand(Dp*Dm-((b*b+d*d-c*c-e*e)**2+4*(b*e-c*d)**2))==0)
eq(bracket(L,V[1],g),-V[2]);eq(bracket(R,V[1],g),V[3]);eq(bracket(R,V[2],g),V[4])
u,v,r,t,s,w=sy.symbols('u v r t s w');U=sy.Matrix([u*r,-v*r,s,0]);T=sy.Matrix([v*t,u*t,0,w]);sg=sy.diag(*g)
eq(coords(sg*(U*T.T-T*U.T)*sg),sy.Matrix([-r*t*(u*u+v*v),s*t*v,-s*t*u,-r*w*u,-r*w*v,s*w]))
check(sy.expand((c*v)*(-b*v)-(-c*u)*(-b*u)+b*c*(u*u+v*v))==0)
Os=sy.Matrix([0,0,c,b,0,0]);Ms=sy.Matrix([a,0,c,b,0,d]);eq(bracket(L,bracket(L,Ms,h),h),Os)
eq(-b*bracket(R,Os,h)+c*bracket(L,Os,h),(b*b-c*c)*V[1]);eq(c*bracket(R,Os,h)-b*bracket(L,Os,h),(b*b-c*c)*V[4]);eq(bracket(L,V[1],h),-V[2]);eq(bracket(L,V[4],h),-V[3])
eq(bracket(L+R,M,h),sy.Matrix([0,-(c+d),-(b+e),-(b+e),-(c+d),0]))
T0=sy.Matrix([a,b,-c,c,-b,d]);z1,z2,z3,z4=sy.symbols('z1 z2 z3 z4');T1=sy.Matrix([z1,z2,-z3,z3,-z2,z4]);Bbr=bracket(T0,T1,h);check(sy.expand(Bbr[1]+Bbr[4])==0);check(sy.expand(Bbr[2]+Bbr[3])==0)
# Sign-conjugation, including the exact operator equation (D B D)D = DB.
for sg in [sy.diag(*g),sy.diag(*h)]:check(sg*bmat(M)*sg*sg == sg*bmat(M))
print('R177 symbolic checks PASS',checks,flush=True)
counts=Counter()
for b,c,d in product(range(1,8),repeat=3):counts[model(b,c,d)]+=1
check(counts==Counter({(3,3,3,3,3,8):49,(4,4,6,4,6,15):10,(4,6,6,6,6,15):284}))
print('R177 exact model PASS',checks,'assertions, 343 triples; (dim, positive, twist P, Q, R, combined P):',dict(counts),flush=True)
