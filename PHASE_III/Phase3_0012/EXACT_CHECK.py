from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(3012)
checks=0
def check(p):
    global checks
    assert p
    checks+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def scale(c,a):return tuple(c*x for x in a)
def sub(a,b):return add(a,scale(-1,b))
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def outer(a,b,x):return scale(dot(b,x),a)
def proj(x,n):return tuple(v if i<n else F(0) for i,v in enumerate(x))
def J(x,n=None):
    if n is None:n=len(x)//2
    return tuple(((-x[i+1] if i%2==0 else x[i-1]) if i<2*n else F(0)) for i in range(len(x)))
def I4(x):a,b,c,d=x;return (-c,d,a,-b)
def mv(A,x):return tuple(dot(row,x) for row in A)
def matmul(A,B):return tuple(tuple(dot(row,col) for col in zip(*B)) for row in A)
def unit(d,i):return tuple(F(j==i) for j in range(d))
def sq(x):return dot(x,x)
for d in range(4,17,2):
    for _ in range(80):
        x=tuple(F(rng.randint(-12,12),rng.randint(1,9)) for _ in range(d+2))
        y=tuple(F(rng.randint(-12,12),rng.randint(1,9)) for _ in range(d+2))
        # V first d coordinates; J_ext defined on V plus explicit orthogonal complement.
        X=proj(x,d);Y=proj(y,d)
        check(J(J(x,d//2),d//2)==scale(-1,X))
        check(dot(J(x,d//2),y)==-dot(x,J(y,d//2)))
        check(sq(x)==sq(J(x,d//2))+sq(sub(x,X)))
        check(sq(J(x,d//2))<=sq(x))
        for n in range(d//2+1):
            check(J(J(x,n),n)==scale(-1,proj(x,2*n)))
            check(sq(sub(J(x,d//2),J(x,n)))==sq(sub(X,proj(X,2*n))))
        A=tuple(tuple(F(rng.randint(-5,5),rng.randint(1,5)) for _ in range(d)) for _ in range(d))
        K=sum(sq(row) for row in A);xx=X[:d];T=mv(A,xx)
        for n in range(d//2+1):
            p=proj(xx,2*n);c=proj(mv(A,p),2*n)
            check(c==tuple(sum(A[j][i]*xx[i] for i in range(2*n)) if j<2*n else F(0) for j in range(d)))
            check(sq(sub(T,c))<=K*sq(sub(xx,p))+sq(sub(T,proj(T,2*n))))
        # Commutant coefficient extractor, valid for arbitrary A, not assuming diagonal.
        for i in range(d):
            left=mv(A,outer(unit(d,0),unit(d,i),xx))
            right=outer(unit(d,0),unit(d,i),mv(A,xx))
            check(left[0]-right[0]==A[0][0]*xx[i]-mv(A,xx)[i])
for a,b,c,d in product(range(-3,4),repeat=4):
    v=tuple(map(F,(a,b,c,d)))
    check(I4(I4(v))==scale(-1,v));check(J(J(v))==scale(-1,v))
    check(I4(J(v))==scale(-1,J(I4(v))))
    check(I4(J(I4(J(v))))==scale(-1,v));check(sq(I4(v))==sq(v));check(sq(J(v))==sq(v))
# Actual spectral pattern includes an independent 1-eigenspace and 0-eigenspace.
for p in range(1,8):
  for q in range(1,8):
    U=(F(p),F(q),F(2),F(0),F(0));N=sq(U);v=unit(5,3);w=unit(5,4)
    Q=lambda x:tuple(x[i] if i in (0,3) else F(0) for i in range(5))
    P=lambda x:add(add(scale(1/N,outer(U,U,x)),outer(v,v,x)),outer(w,w,x))
    A=lambda x:P(Q(P(x)));lam=F(p*p,N);B=lambda x:scale(1/(lam*(1-lam)),sub(A(x),A(A(x))))
    for i in range(5):
      x=unit(5,i);check(P(P(x))==P(x));check(B(x)==scale(1/N,outer(U,U,x)))
      check(A(v)==v and A(w)==scale(0,w))
      Z=sub(U,Q(U));C=lambda x:sub(x,Q(x))
      check(scale(N,C(B(C(x))))==outer(Z,Z,x))
# Orthogonal residual with exact tail. Test bound on rank-one operator difference.
for a,b,c in product(range(1,7),repeat=3):
    z=(F(a,3),F(0),F(0));tail=(F(0),F(b,5),F(c,7));zn=add(z,tail);B=sq(tail);zz=sq(z)
    for v in (unit(3,0),unit(3,1),unit(3,2),(F(2),F(-1),F(3))):
      err=sub(outer(zn,zn,v),outer(z,z,v))
      check(err==add(outer(tail,zn,v),outer(z,tail,v)))
      check(sq(err)<=2*B*(2*zz+B)*sq(v))
      check(sq(sub(z,zn))==B)
print('PASS',checks,'exact rational assertions; finite algebraic models, not Omega or Lean execution')
