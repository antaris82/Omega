"""Independent exact models, not proofs about the named Lean completion."""
from fractions import Fraction as F

def clean(x):
    return {k:v for k,v in x.items() if v}
def add(x,y):
    z=dict(x)
    for k,v in y.items(): z[k]=z.get(k,0)+v
    return clean(z)
def scale(a,x): return clean({k:a*v for k,v in x.items()})
def proj(n,x): return {k:v for k,v in x.items() if k>=n}
def shift(n,x): return {k+n:v for k,v in x.items()}
def C(x): return shift(1,proj(0,x))
def A(x): return proj(0,shift(-1,x))
def K(n,x): return add(proj(n,x),scale(-1,proj(n+1,x)))
def J(x): return add(shift(1,K(0,x)),scale(-1,K(0,shift(-1,x))))
def R(x): return add(scale(2,proj(1,x)),scale(-1,x))
# Infinite integer-indexed model evaluated exactly on finite supports, no artificial upper cutoff.
x={-3:F(2,5),0:F(3,5),1:F(-1,7),8:F(4,9)}
assert A(C(x))==proj(0,x) and C(A(x))==proj(1,x)
assert add(A(C(x)),scale(-1,C(A(x))))==K(0,x)
assert J(J(x))==scale(-1,add(K(0,x),K(1,x)))
assert R(J(R(x)))==scale(-1,J(x))
assert J({0:1})=={1:1} and J({1:1})=={0:-1}
assert J(J(J(J({0:1}))))=={0:1}
print('PASS: exact finite-support shift model: parent/child products, defect, skew square, reversal, four-cycle')
# Weighted orthogonal coordinates for the mixed two-projection plane.
e=F(1,8); w=(e,1-e); h=(F(1),F(1))
def ip(x,y): return sum(a*b*t for a,b,t in zip(x,y,w))
def mul(k,x): return tuple(k*a for a in x)
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
def P(x): return mul(ip(h,x),h)
def G(x): return (x[0],-x[1])
def D(x): return sub(x,mul(2,P(x)))
y=D(G(h)); z=G(D(h)); ey=sub(y,P(y)); ez=sub(z,P(z))
assert P(y)==P(z) and ey==mul(-1,ez)
assert ip(ey,ey)==ip(ez,ez)==F(7,16)
assert ip(y,y)==ip(z,z)==1 and ip(y,z)==F(1,8)
assert ip(sub(y,z),sub(y,z))==F(7,4) and ip(y,z)**2==F(1,64)
print('PASS: mixed plane: identical inner projections, opposite escaped vectors, 7/16 leak, 7/4 distance-square, 1/64 coherent control')
# U versus L on actual coefficients: these are different even on the held input.
c,d=F(4,5),F(3,5); u=(0,0,1,0); l=(0,c,0,d); h=(0,1,0,0)
assert sum(a*b for a,b in zip(h,u))==0
assert sum(a*b for a,b in zip(h,l))==c and sum(a*a for a in l)==1
print('PASS: fixed-cell versus geometric-shift witness (coordinate model)')
