from fractions import Fraction as F
from itertools import product
from math import isqrt,gcd
checks=0
def check(v):
 global checks
 assert v
 checks+=1

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(k,x): return tuple(k*a for a in x)
def sub(x,y): return add(x,scale(-1,y))
def dot(x,y): return sum((a*b for a,b in zip(x,y)), F(0))
def proj(x,basis):
 a,b=basis
 assert dot(a,b)==0
 return add(scale(dot(x,a)/dot(a,a),a),scale(dot(x,b)/dot(b,b),b))
def E(x): return dot(x,x)
def eye(n,i): return tuple(F(j==i) for j in range(n))
def projShell(x,inds,signs):
 n=len(x); normal=tuple(F(signs[inds.index(i)]) if i in inds else F(0) for i in range(n));coord=tuple(x[i] if i in inds else F(0) for i in range(n))
 return sub(coord,scale(dot(coord,normal)/len(inds),normal))
def setup(bmax,cmax):
 # common edge 0 is outgoing from the left centre and incoming to the right centre.
 # left incoming edge 1, bmax-1 additional outgoing edges, right cmax outgoing edges.
 n=1+bmax+cmax
 left=lambda b: ([0,1]+list(range(2,b+1)),[1,-1]+[1]*(b-1))
 right=lambda c: ([0]+list(range(bmax+1,bmax+1+c)),[-1]+[1]*c)
 xi=eye(n,0)
 A=lambda b:projShell(xi,*left(b));B=lambda c:projShell(xi,*right(c))
 return A,B

def wt(n): return F(n,n+1)
def rootsq(q):
 assert q>0
 n,d=isqrt(q.numerator),isqrt(q.denominator)
 return F(n,d) if n*n==q.numerator and d*d==q.denominator else None

def commonpolar(source,target,k,x):
 b,X=source;c,Y=target
 assert b==c
 return add(scale(dot(x,b)/E(b),c),scale(k*dot(x,X)/E(X),Y))

# Check actual shell projections from finite signed edge coordinates, not just formulas.
A,B=setup(10,10)
for b,c,d in product(range(1,11),repeat=3):
 a,m,z=map(wt,(b,c,d))
 x,y,xx=A(b),B(c),A(d)
 X=sub(x,scale(a,y));Y=sub(xx,scale(z,y))
 h=wt(min(b,d))-a*z*m
 check(E(x)==a);check(E(y)==m);check(dot(x,y)==a*m)
 check(E(X)==a*(1-a*m));check(E(Y)==z*(1-z*m));check(dot(X,y)==dot(Y,y)==0)
 check(dot(x,xx)==wt(min(b,d)));check(dot(X,Y)==h);check(h>0)
 check(proj(X,(y,Y))==scale(h/E(Y),Y));check(proj(y,(y,Y))==y)
 v,w=E(X),E(Y);k=rootsq(v/w)
 if k is not None:
  for p,q in [(F(1),F(0)),(F(0),F(1)),(F(3,5),F(-2,7))]:
   U=add(scale(p,y),scale(q,X));V=commonpolar((y,X),(y,Y),k,U)
   check(E(U)==E(V));check(commonpolar((y,Y),(y,X),1/k,V)==U)
   check(proj(U,(y,Y))==commonpolar((y,X),(y,Y),k,add(scale(p,y),scale(h/(w*k)*q,X))))
 # right change analogous, actual edge geometry
 x,y,yy=A(b),B(c),B(d)
 X=sub(y,scale(m,x));Y=sub(yy,scale(z,x))
 check(dot(X,Y)==wt(min(c,d))-m*z*a);check(E(X)==m*(1-m*a));check(E(Y)==z*(1-z*a))

# Exact rational, nonflat square. All markings at the SAME adjacent centres, nested.
A,B=setup(6,25)
a0,a1,m0,m1=map(wt,(1,6,1,25));a=[a0,a1];m=[m0,m1]
u=lambda i,j:a[i]*(1-a[i]*m[j]);v=lambda i,j:m[j]*(1-a[i]*m[j])
p0,p1,q0,q1=[rootsq(x) for x in [u(0,0)/u(1,0),u(0,1)/u(1,1),v(0,0)/v(0,1),v(1,0)/v(1,1)]]
check((p0,p1,q0,q1)==(F(7,8),F(21,16),F(13,15),F(13,10)))
A0,A1,B0,B1=A(1),A(6),B(1),B(25);As=[A0,A1];Bs=[B0,B1]

def L(i,j,k,s,U):
 X=sub(As[i],scale(a[i],Bs[j]));Y=sub(As[k],scale(a[k],Bs[j]));res=commonpolar((Bs[j],X),(Bs[j],Y),s,U)
 check(E(U)==E(res));check(dot(X,Y)>0);check(s>0);check(s*s*E(Y)==E(X));check(proj(U,(Bs[j],Y))==commonpolar((Bs[j],X),(Bs[j],Y),s,add(scale(dot(U,Bs[j])/E(Bs[j]),Bs[j]),scale(dot(U,X)/E(X)*dot(X,Y)/(s*E(Y)),X))))
 return res

def R(i,j,k,s,U):
 X=sub(Bs[j],scale(m[j],As[i]));Y=sub(Bs[k],scale(m[k],As[i]));res=commonpolar((As[i],X),(As[i],Y),s,U)
 check(E(U)==E(res));check(dot(X,Y)>0);check(s>0);check(s*s*E(Y)==E(X));check(proj(U,(As[i],Y))==commonpolar((As[i],X),(As[i],Y),s,add(scale(dot(U,As[i])/E(As[i]),As[i]),scale(dot(U,X)/E(X)*dot(X,Y)/(s*E(Y)),X))))
 return res

def coords(U,A,B):
 aa,bb,ab=E(A),E(B),dot(A,B);det=aa*bb-ab*ab
 x,y=dot(U,A),dot(U,B)
 ans=((bb*x-ab*y)/det,(aa*y-ab*x)/det)
 check(add(scale(ans[0],A),scale(ans[1],B))==U)
 return ans

cols=[]
for U in [A0,B0]:
 P=R(1,0,1,q1,L(0,0,1,p0,U)); Q=L(0,1,1,p1,R(0,0,1,q0,U))
 check(P!=Q)
 H=R(0,1,0,1/q0,L(1,1,0,1/p1,P));cols.append(coords(H,A0,B0))
 back=R(0,1,0,1/q0,L(1,1,0,1/p1,Q));check(back==U)
 check(E(H)==E(U));check(H!=U)
 if U==A0:
  check(coords(P,A1,B1)==(F(17,16),F(-13,40)))
  check(coords(Q,A1,B1)==(F(21,16),F(-5,8)))
check(cols==[(F(80,91),F(19,91)),(F(-19,91),F(99,91))])
H=((cols[0][0],cols[1][0]),(cols[0][1],cols[1][1]));G=((E(A0),dot(A0,B0)),(dot(A0,B0),E(B0)))
mm=lambda M,N:tuple(tuple(sum(M[i][k]*N[k][j] for k in range(2)) for j in range(2)) for i in range(2))
tr=lambda M:tuple(zip(*M))
check(mm(mm(tr(H),G),H)==G);check(H[0][0]*H[1][1]-H[0][1]*H[1][0]==1);check(H[0][0]+H[1][1]==F(179,91))
# Trace recurrence: gcd(179,91)=1 => numerator coprime to 91 for all n>=1 (induction in the report).
check(gcd(179,91)==1);a_prev,a_now=2,179
for n in range(1,101):
 check(gcd(a_now,91)==1);check(a_now!=2*91**n)
 a_prev,a_now=a_now,179*a_now-91**2*a_prev
print('R169 exact model PASS',checks,'assertions; nested marking cross-pairings, projection factorization, two paths and infinite-order rational holonomy')
print('path LR on A0 = (17/16,-13/40); path RL = (21/16,-5/8); H = [[80,-19],[19,99]]/91')
