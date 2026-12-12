from fractions import Fraction as F
from math import asin, sqrt, cos, sin, hypot
from decimal import Decimal, localcontext

def mul(A,B):
 return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def power(A,n):
 R=((F(1),F(0)),(F(0),F(1)))
 while n:
  if n&1:R=mul(R,A)
  A=mul(A,A);n//=2
 return R

def energy(z,g):return z[0]**2+g*z[1]**2

def apply(A,z):return tuple(sum(a*b for a,b in zip(row,z)) for row in A)
checks=0
for p in range(2,81):
 l=F(p-1,p**3); g=l*(1-l); c=2*l-1; G=p*p*g
 U=((c,2*p*g),(-F(2,p),c))
 assert c*c+4*g==1; checks+=1
 assert G==(1-F(1,p))*(1-l);checks+=1
 assert 0<l<F(1,p*p) and 0<G<1;checks+=1
 assert 1-G<=F(1,p)+F(1,p*p);checks+=1
 for a in range(-2,3):
  for b in range(-2,3):
   z=(F(a,3),F(b,5)); y=apply(U,z)
   assert energy(y,G)==energy(z,G);checks+=1
   assert energy(apply(U,y),G)==energy(z,G);checks+=1
 for n in (0,1,2,7,13):
  M=power(U,2*n)
  assert energy(apply(M,(F(3,5),F(4,5))),G)==energy((F(3,5),F(4,5)),G);checks+=1
print('Exact rational identities and orbit checks:',checks)
print('p,lambda,p^2*g,coordinate_error_at_t=1,angle_error_bound')
for p in (4,8,16,32,64,128,256):
 l=F(p-1,p**3);g=l*(1-l);G=p*p*g;c=2*l-1;U=((c,2*p*g),(-F(2,p),c));n=p//4
 a,b=apply(power(U,2*n),(F(1),F(0)))
 err=hypot(float(a)-cos(1),float(b)-sin(1))
 bound=4/p+1/p+1/(3*p*p)
 # phase error in exactly orthonormal chart; rational chart has a separate metric distortion
 phase_err=abs(n*4*asin(sqrt(float(l)))-1)
 assert phase_err<=bound
 print(p, str(l), f'{float(G):.10f}', f'{err:.10f}', f'{bound:.10f}',sep=',')
print('Floating comparison only: analytic angle bound is proved separately, not by these samples.')
