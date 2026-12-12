"""Exact rational checks of the finite Gram formula and first-round data; no native kernel claim."""
from fractions import Fraction as F

def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return [list(x) for x in zip(*A)]
def sub(A,B):return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
def I(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def outer(v):return [[a*b for b in v] for a in v]
def add(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def energy(x):return mul(tr(x),x)[0][0]
def column(x):return [[F(a)] for a in x]
def solve(A,b):
 n=len(A);a=[list(x)+[v[0]] for x,v in zip(A,b)]
 for i in range(n):
  j=next(j for j in range(i,n) if a[j][i]);a[i],a[j]=a[j],a[i]
  c=a[i][i];a[i]=[x/c for x in a[i]]
  for j in range(n):
   if j!=i:
    c=a[j][i];a[j]=[x-c*y for x,y in zip(a[j],a[i])]
 return [[x[-1]] for x in a]
# Orthogonal projection models with two real track precursors and separate auxiliary coordinates.
U=[[F(i==j) for j in range(2)] for i in range(6)]
p=[F(2,3),0,F(2,3),F(1,3),0,0];q=[0,F(2,3),0,0,F(2,3),F(1,3)]
P=add(outer(p),outer(q));D=sub(I(6),P);assert mul(P,P)==P and mul(D,D)==D
V=mul(D,U);G=mul(tr(V),V);assert G==[[F(5,9),0],[0,F(5,9)]]
num=0
for a in range(-4,5):
 for b in range(-4,5):
  f=column([a,b]);c=solve(G,f);x=mul(V,c)
  assert mul(P,x)==column([0]*6) and mul(tr(U),x)==f
  assert energy(x)==F(9,5)*(a*a+b*b)
  assert energy(x)>=energy(f)+energy(mul(P,mul(U,f)))
  num+=1
# Identical diagonal visibility, distinct feasibility of mixed history.
U2=[[F(i==j) for j in range(2)] for i in range(4)]
D1=[[F(1,2),0,F(1,2),0],[0,F(1,2),0,F(1,2)],[F(1,2),0,F(1,2),0],[0,F(1,2),0,F(1,2)]]
D2=[[F(1,2),F(1,2),0,0],[F(1,2),F(1,2),0,0],[0,0,0,0],[0,0,0,0]]
assert mul(D1,D1)==D1 and mul(D2,D2)==D2
G1=mul(tr(U2),mul(D1,U2));G2=mul(tr(U2),mul(D2,U2));assert [G1[i][i] for i in range(2)]==[G2[i][i] for i in range(2)]
f=column([1,-1]);assert mul(G2,f)==column([0,0]);assert mul(G1,solve(G1,f))==f
# Exact rational finite-cut restrictions of the two abstract delay countermodels.
for n in range(2,13):
 k=n+2;p=[F(0)]*k;p[0]=p[-2]=F(2,3);p[-1]=F(1,3)
 P1=outer(p);P2=[row[:] for row in P1]
 for j in range(1,n):P2[j][j]=F(1)
 assert mul(P1,P1)==P1 and mul(P2,P2)==P2
 for j in range(n):
  e=column([int(i==j) for i in range(k)]);assert energy(mul(P1,e))==(F(4,9) if j==0 else 0)
  assert energy(mul(P2,e))==(F(4,9) if j==0 else 1)
print('PASS',num,'first-round exact rational synthesis pairs; same-diagonal singular counterexample; 11 finite delay countermodel restrictions.')
print('Analytic compatible-Hilbert comparison only; not an Omega kernel test.')
