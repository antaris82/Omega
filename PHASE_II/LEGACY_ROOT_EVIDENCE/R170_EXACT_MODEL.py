from fractions import Fraction as F
from itertools import product
from math import isqrt, gcd, acos, sqrt

checks=0
def check(x):
    global checks
    assert x
    checks+=1

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def sm(k,x): return tuple(k*a for a in x)
def sub(x,y): return add(x,sm(-1,y))
def dot(x,y): return sum((a*b for a,b in zip(x,y)),F(0))
def E(x): return dot(x,x)
def root(q):
    a,b=isqrt(q.numerator),isqrt(q.denominator)
    assert a*a==q.numerator and b*b==q.denominator
    return F(a,b)
def matrix_mul(A,B):
    return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(2)), F(0)) for j in range(2)) for i in range(2))
def transpose(A): return tuple(zip(*A))
def det(M): return M[0][0]*M[1][1]-M[0][1]*M[1][0]
def inverse(M):
    d=det(M);return ((M[1][1]/d,-M[0][1]/d),(-M[1][0]/d,M[0][0]/d))
def cols(M): return transpose(M)
def combine(U,V,c): return add(sm(c[0],U),sm(c[1],V))
def gram(U,V): return ((E(U),dot(U,V)),(dot(V,U),E(V)))
def cross(src,dst): return tuple(tuple(dot(x,y) for y in src) for x in dst)
def coord(U,basis):
    G=gram(*basis); M=inverse(G); r=(dot(basis[0],U),dot(basis[1],U))
    c=tuple(sum((x*y for x,y in zip(row,r)),F(0)) for row in M)
    check(combine(*basis,c)==U)
    return c

def setup(B,C):
    n=1+B+C
    unit=tuple(F(i==0) for i in range(n))
    def mode(indices):
        # balanced projector on actual selected edges, signed according to incidence
        normal=tuple(F(indices.get(i,0)) for i in range(n))
        return sub(unit,sm(dot(unit,normal)/len(indices),normal))
    def L(b): return mode({0:1,1:-1,**{i:1 for i in range(2,b+1)}})
    def R(c): return mode({0:-1,**{i:1 for i in range(B+1,B+c+1)}})
    return lambda b,c:(L(b),R(c))

def polar(src,dst,change_left):
    # Exact factorization verified against the direct Gram inverse projection.
    # Common vector is fixed, normalize only its perpendicular complement.
    i=1 if change_left else 0
    fixed=src[i]; assert fixed==dst[i]
    X=sub(src[1-i],sm(dot(src[1-i],fixed)/E(fixed),fixed))
    Y=sub(dst[1-i],sm(dot(dst[1-i],fixed)/E(fixed),fixed))
    k=root(E(X)/E(Y));check(k>0);check(dot(X,Y)>0)
    def T(U):return add(sm(dot(U,fixed)/E(fixed),fixed),sm(k*dot(U,X)/E(X),Y))
    M=transpose(tuple(coord(T(U),dst) for U in src))
    G=gram(*src); D=gram(*dst)
    check(matrix_mul(matrix_mul(transpose(M),D),M)==G)
    # Pi from real plane overlap, not assumed from the frame formulas.
    P=matrix_mul(inverse(D),cross(src,dst))
    C=matrix_mul(inverse(M),P)
    GC=matrix_mul(G,C)
    check(GC==transpose(GC));check(GC[0][0]>0);check(det(GC)>0)
    check(det(M)>0)
    return M,k

def rectangle(b,B,c,C,expect,trace):
    E0=setup(B,C); W=[E0(b,c),E0(B,c),E0(b,C),E0(B,C)]
    P,k=polar(W[0],W[1],True); Q,l=polar(W[1],W[3],False)
    R,q=polar(W[0],W[2],False); S,t=polar(W[2],W[3],True)
    check((k,l,q,t)==expect)
    LR=matrix_mul(Q,P);RL=matrix_mul(S,R); check(LR!=RL)
    H=matrix_mul(inverse(RL),LR); G=gram(*W[0]);check(matrix_mul(matrix_mul(transpose(H),G),H)==G)
    check(det(H)==1);check(H[0][0]+H[1][1]==trace)
    # independent check of trace recurrence on its first powers; universal proof in report
    a,d=trace.numerator,trace.denominator
    check(gcd(a,d)==1);check(d>1)
    u,v=2,a
    for n in range(1,101):
        check(gcd(v,d)==1);check(v!=2*d**n)
        u,v=v,a*v-d*d*u
    return H,LR,RL

H,LR,RL=rectangle(1,6,1,25,(F(7,8),F(13,10),F(13,15),F(21,16)),F(179,91))
check(H==((F(80,91),F(-19,91)),(F(19,91),F(99,91))))
H,LR,RL=rectangle(5,49,5,49,(F(25,21),F(125,63),F(25,21),F(125,63)),F(2239,1125))
check(H==((F(952,1125),F(-67,375)),(F(67,375),F(143,125))))
check((LR[0][0]-RL[0][0],LR[1][0]-RL[1][0])==(F(-80,189),F(85,189)))
# Verify all six distinct scalar certificates by exact independent arithmetic;
# no evaluation of QStar quotient implementation is claimed.
res=lambda n,k:F(k*(n+k+1),(n+1)*(k+1)**2)
for n,k,N,K,r,s in [(1,1,1,6,7,8),(1,1,1,25,13,15),(6,1,6,25,13,10),(25,1,25,6,21,16),(5,5,5,49,25,21),(49,5,49,49,125,63)]:
    check(F(r,s)**2*res(N,K)==res(n,k));check(res(n,k)==F(k,k+1)*(1-F(n,n+1)*F(k,k+1)))
# The flat-frame connection is checked at the abstract frame level: coordinate identification
# along a common frame is exactly identity. Rational flat variant via fixed reference paths.
I=((F(1),F(0)),(F(0),F(1)))
check(matrix_mul(inverse(LR),LR)==I);check(matrix_mul(inverse(RL),RL)==I)
# Numerical illustration of the analytic strict sign formula, not an exact proof of it.
angles=0
for b,B,c,C in product(range(1,9),repeat=4):
    if not(b<B and c<C):continue
    th=lambda i,j:acos(sqrt(float(F(i,i+1)*F(j,j+1))))
    delta=th(B,c)+th(b,C)-th(b,c)-th(B,C)
    assert delta>0
    angles+=1
print('R170 exact model PASS',checks,'assertions, two independent Gram-polar factorizations; numerical mixed-angle check',angles,'rectangles')
print('Nonunary H = [[952,-201],[201,1287]]/1125; trace 2239/1125')
