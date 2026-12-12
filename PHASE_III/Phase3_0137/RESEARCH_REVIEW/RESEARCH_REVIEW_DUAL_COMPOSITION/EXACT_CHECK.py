from itertools import product
from fractions import Fraction as F

def add(a,b): return tuple(x+y for x,y in zip(a,b))
def neg(a): return tuple(-x for x in a)
def smul(k,a): return tuple(k*x for x in a)
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def cross(a,b): return tuple(a[(i+1)%3]*b[(i+2)%3]-a[(i+2)%3]*b[(i+1)%3] for i in range(3))
def hm(h,k):
 a,x=h[0],h[1:]; b,y=k[0],k[1:]
 return (a*b-dot(x,y),)+add(add(smul(a,y),smul(b,x)),cross(x,y))
def hc(h): return (h[0],)+neg(h[1:])
def hn(h): return dot(h,h)
def zm(z,w):
 a,x,l,d=z[0],z[1:4],z[4:7],z[7]; b,y,m,e=w[0],w[1:4],w[4:7],w[7]
 return (a*b+dot(m,x),)+add(add(smul(a,y),smul(e,x)),neg(cross(l,m)))+add(add(smul(b,l),smul(d,m)),cross(x,y))+(d*e+dot(l,y),)
def zn(z): return z[0]*z[7]-dot(z[1:4],z[4:7])
def emb(h): return (h[0],)+neg(h[1:])+h[1:]+(h[0],)
def dbl(h,k): return (h[0]+k[0],)+add(neg(h[1:]),k[1:])+add(h[1:],k[1:])+(h[0]-k[0],)
def undbl(z): return ((F(z[0]+z[7],2),)+tuple(F(l-x,2) for x,l in zip(z[1:4],z[4:7])),(F(z[0]-z[7],2),)+tuple(F(l+x,2) for x,l in zip(z[1:4],z[4:7])))
def cd(h,k,u,v,gamma=1): return add(hm(h,u),smul(gamma,hm(hc(v),k))),add(hm(v,h),hm(k,hc(u)))
def basis(n): return [tuple(int(i==j) for i in range(n)) for j in range(n)]
B4=basis(4); B8=basis(8); ell=(1,0,0,0,0,0,0,-1); one=(1,0,0,0,0,0,0,1)
checks=0
for h,k in product(B4,repeat=2):
 assert zm(emb(h),emb(k))==emb(hm(h,k)); checks+=1
assert zm(ell,ell)==one and zn(ell)==-1
for z,w in product(B8,repeat=2):
 h,k=z[:4],z[4:];u,v=w[:4],w[4:]
 assert zm(dbl(h,k),dbl(u,v))==dbl(*cd(h,k,u,v)); checks+=1
for z in B8+[add(x,y) for x,y in product(B8,repeat=2)]:
 assert dbl(*undbl(z))==z
 h,k=z[:4],z[4:]; assert undbl(dbl(h,k))==(h,k)
 assert zn(dbl(h,k))==hn(h)-hn(k); checks+=3
print('Quaternion and Cayley-Dickson basis/polarisation checks:',checks,'PASS')
# Exact graph test in coordinate basis; no floating point.
import itertools
# G_T = I + 11^T. Counterexample for naive metric graph.
x=(1,0,0);y=(0,1,0)
def g(x): return add(x,(sum(x),)*3)
def graph(a,x): return (a,)+x+neg(g(x))+(a,)
z=zm(graph(0,x),graph(0,y)); assert z[4:7]!=neg(g(z[1:4]))
print('Natural metric graph fails: product =',z)
# Square-class certificates using valuations of exact rational determinants.
def v(n,p):
 k=0
 while n%p==0: n//=p;k+=1
 return k
def sqclass(x):
 x=F(x); n,d=x.numerator,x.denominator
 out=1
 for p in (2,3,7):
  if (v(n,p)-v(d,p))%2:out*=p
 return out
for q in (4,8):
 got=[sqclass(q*t**(q-1)) for t in (F(1),F(q-1,q),F(1,q))]
 assert got==({4:[1,3,1],8:[2,7,1]}[q]);print('q=',q,'determinant square classes:',got)
# Scalar graph obstruction 4 t^3 = 1: valuation at 2 must be 3 v(t) = -2.
assert (-2)%3!=0
print('Scalar metric graph obstruction: v_2(t) would be -2/3: PASS')
# Existing Zorn derivation coordinate formulas and their common norm-preserving sector.
Z3=(0,0,0); ZM=(Z3,Z3,Z3)
def mv(M,x):return tuple(dot(row,x) for row in M)
def tr(M):return tuple(zip(*M))
def deriv(M,n,b,z):
 a,x,l,d=z[0],z[1:4],z[4:7],z[7]
 s=dot(l,n)-dot(b,x)
 return (s,)+add(add(mv(M,x),smul(d-a,n)),cross(b,l))+add(add(neg(mv(tr(M),l)),neg(cross(n,x))),smul(a-d,b))+(-s,)
def nplus(z):
 h,k=undbl(z);return hn(h)+hn(k)
def pol(norm,z,w):return norm(add(z,w))-norm(z)-norm(w)
checks=0
gens=[]
for i,j in itertools.combinations(range(3),2):
 M=tuple(tuple(int((a,b)==(i,j))-int((a,b)==(j,i)) for b in range(3)) for a in range(3))
 gens.append((M,Z3,Z3))
for n in basis(3):gens.append((ZM,n,neg(n)))
for M,n,b in gens:
 for z,w in product(B8,repeat=2):
  dz,dw=deriv(M,n,b,z),deriv(M,n,b,w)
  assert deriv(M,n,b,zm(z,w))==add(zm(dz,w),zm(z,dw))
  assert pol(nplus,dz,w)+pol(nplus,z,dw)==0
  assert pol(zn,dz,w)+pol(zn,z,dw)==0
  checks+=3
 for h in B4:
  assert undbl(deriv(M,n,b,emb(h)))[1]==(0,0,0,0);checks+=1
# Counterexample: traceless symmetric M, a genuine split derivation, fails N+.
M=((1,0,0),(0,-1,0),(0,0,0));z=emb(B4[1]);dz=deriv(M,Z3,Z3,z)
assert undbl(dz)[1]!=(0,0,0,0)
# The infinitesimal form of mixed-block failure: positive norm changes at some input.
assert any(pol(nplus,deriv(M,Z3,Z3,z),z)!=0 for z in [add(a,b) for a,b in product(B8,repeat=2)])
print('Common six-generator derivation identities:',checks,'PASS')
# Explicit family of common compact/split algebra automorphisms, with rational unit quaternions.
unit_h=[B4[0],B4[1],(F(3,5),F(4,5),0,0),(F(1,2),)*4]
checks=0
for p,r,gamma in product(unit_h,unit_h,(-1,1)):
 assert hn(p)==hn(r)==1
 def T(h,k):return hm(hm(p,h),hc(p)),hm(hm(r,k),hc(p))
 for z,w in product(B8,repeat=2):
  h,k=z[:4],z[4:];u,v=w[:4],w[4:]
  assert T(*cd(h,k,u,v,gamma))==cd(*T(h,k),*T(u,v),gamma);checks+=1
print('Common automorphism basis checks:',checks,'PASS')
