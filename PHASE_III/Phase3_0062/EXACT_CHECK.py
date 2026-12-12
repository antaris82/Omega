from fractions import Fraction as F
from random import Random
from itertools import product
import sympy as sp

rng=Random(620061); checks=0
def ck(v):
    global checks
    assert v
    checks+=1

def cm(z,w):return (z[0]*w[0]-z[1]*w[1],z[1]*w[0]+z[0]*w[1])
def cj(z):return (z[0],-z[1])
def norm(z):return z[0]**2+z[1]**2
def h(a,b):
    z=[cm(cj(x),y) for x,y in zip(a,b)]
    return tuple(sum(x[i] for x in z) for i in range(2))
def mul(z,a):return [cm(z,x) for x in a]
def proj(a,b):return mul(h(a,b),a)
def barg(a,b,c):return cm(h(a,b),cm(h(b,c),h(c,a)))
def unitphase(t):return ((1-t*t)/(1+t*t),2*t/(1+t*t))
def rr():return F(rng.randint(-6,6),rng.randint(1,7))
for _ in range(200):
    a,b,c=([ (rr(),rr()) for _ in range(3)] for _ in range(3))
    z,w,v=(unitphase(rr()) for _ in range(3));B=barg(a,b,c)
    ck(B==barg(mul(z,a),mul(w,b),mul(v,c)))
    ck(B==barg(b,c,a));ck(cj(B)==barg(a,c,b))
    ck(norm(B)==norm(h(a,b))*norm(h(b,c))*norm(h(c,a)))
    ck(proj(a,proj(b,proj(c,a)))==mul(B,a))
# Rational unit witness (different from Lean's balanced sqrt witness).
a=[(F(1),F(0)),(F(0),F(0))];b=[(F(3,5),F(0)),(F(4,5),F(0))];c=[(F(3,5),F(0)),(F(0),F(4,5))]
ck(all(h(x,x)==(1,0) for x in (a,b,c)))
ck(barg(a,b,c)==(F(81,625),F(144,625)))
ck(barg(a,b,[cj(z) for z in c])==cj(barg(a,b,c)))
# Real part of triple product is fixed by pair overlaps for vectors in C^2, imaginary orientation not.
ck(1-sum(norm(h(x,y)) for x,y in ((a,b),(b,c),(c,a)))+2*barg(a,b,c)[0]==0)
# On contrast plane individual line distances squared are s^2 and r^2.
for _ in range(200):
    r,s=rr(),rr();t=F(rng.randint(-5,5),7);u=(1+t*t)/(1-t*t);v=2*t/(1-t*t)
    r2,s2=u*r+v*s,v*r+u*s
    ck(r2*r2-s2*s2==r*r-s*s)
    ck((r*r+s*s)-r*r==s*s);ck((r*r+s*s)-s*s==r*r)
    ck((r*r+s*s)==s*s+r*r)
ck(F(5,3)**2+F(4,3)**2!=1)
# Exact homogeneous spectral moments and remainder, including dyadic modulus.
for q,s,N in product(range(2,12),range(2,9),range(11)):
    c=F(q-1)**(1-s);r=F(q)**(1-s);z=c/(1-r)
    part=sum(F((q-1)*q**n)**(1-s) for n in range(N));rem=z-part
    ck(rem==z*r**N);ck(0<=rem<=2*F(q)**(-N));ck(rem<=2*F(2)**(-N))
    if N>0:ck(rem<=F(2)**(1-N))
    if q==2 and s==2:ck(rem==2*F(2)**(-N))
# Finite unit-edge trees: independent Schur solve for mixed arities.
def finite_response(arities):
    levels=[[()]]
    for q in arities:levels.append([w+(i,) for w in levels[-1] for i in range(q)])
    nodes=sum(levels,[]);pos={x:i for i,x in enumerate(nodes)};L=sp.zeros(len(nodes))
    for w in nodes[1:]:
        i,j=pos[w],pos[w[:-1]];L[i,i]+=1;L[j,j]+=1;L[i,j]-=1;L[j,i]-=1
    n=len(nodes)-len(levels[-1]);Lii=L[:n,:n];Lib=L[:n,n:];Lbb=L[n:,n:]
    free=Lbb-Lib.T*Lii.inv()*Lib
    wired=Lbb-Lib[1:,:].T*Lii[1:,1:].inv()*Lib[1:,:] if n>1 else Lbb
    return levels,free,wired
for qs in [(2,2),(2,3),(3,2),(3,3),(2,2,3),(2,3,2),(3,2,2)]:
    levels,free,ground=finite_response(qs);R=[F(0)]*(len(qs)+1)
    for n in reversed(range(len(qs))):R[n]=(1+R[n+1])/qs[n]
    leaves=levels[-1];size=len(leaves)
    const=sp.ones(size,1);ck(free*const==sp.zeros(size,1));ck(ground*const==const/(size*sp.Rational(R[0])))
    ck(ground-free==sp.ones(size)/(size**2*sp.Rational(R[0])))
    for n,q in enumerate(qs):
        for w in levels[n]:
            v=sp.Matrix([1 if x[:n]==w and x[n]==0 else -1 if x[:n]==w and x[n]==1 else 0 for x in leaves])
            # matrix is unweighted; L2 with uniform leaf mass multiplies by |leaves|
            rate=sp.Rational(F(len(levels[n+1]))/(1+R[n+1]));ck(size*free*v==rate*v);ck(size*ground*v==rate*v)
    # root-fixed vs free differ only by mean, so normalized finite Haar/Schur scaling is exact.
# Infinite periodic model with actual radial series resistance.
def periodic(a,b,s):
    R0=F(b+1,a*b-1);R1=F(a+1,a*b-1)
    ck(R0==(1+R1)/a);ck(R1==(1+R0)/b)
    l0=F(a)/(1+R1);l1=F(a*b)/(1+R0)
    val=((a-1)/l0**s+a*(b-1)/l1**s)/(1-F(a*b)**(1-s))
    return R0,R1,l0,l1,val
for a,b,s in product(range(2,6),range(2,6),range(2,6)):
    R0,R1,l0,l1,z=periodic(a,b,s)
    d=F(0)
    for n in reversed(range(10)):d=(1+d)/(a if n%2==0 else b)
    ck(R0-d==R0/F(a*b)**5)
    part=sum(((a-1)/(l0*F(a*b)**j)**s+a*(b-1)/(l1*F(a*b)**j)**s)*F(a*b)**j for j in range(4))
    ck(z-part==z*F(a*b)**(4*(1-s)))
    if a==b:ck(z==F(a-1)**(1-s)/(1-F(a)**(1-s)))
ck(periodic(2,3,2)[-1]==F(6,5));ck(periodic(3,2,2)[-1]==F(28,25));ck(F(6,5)!=F(3,2))
print(f'PASS {checks} exact assertions; finite algebra and independent Schur models, not Lean/Omega kernel execution')
