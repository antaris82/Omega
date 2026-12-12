"""Exact rational counterchecks of derived coordinate identities, not an independent Omega evaluator."""
from fractions import Fraction as F
from random import Random
import sympy as sp
rng=Random(174)

def es(n,i):
    z=sp.zeros(n,1);z[i]=1;return z

histories=0
for n in range(2,13):
    u=[es(n+1,i+1)-es(n+1,0) for i in range(n)]
    r=[a*a.T for a in u]
    for i in range(n):
        for j in range(i+1,n):
            c=(r[i]+r[j])*r[i]-r[i]*(r[i]+r[j])
            assert c==u[j]*u[i].T-u[i]*u[j].T
            x=sp.Matrix([rng.randrange(-5,6) for _ in range(n+1)])
            y=sp.Matrix([rng.randrange(-5,6) for _ in range(n+1)])
            dx=x[1+i]-x[0];dy=x[1+j]-x[0]
            ex=y[1+i]-y[0];ey=y[1+j]-y[0]
            assert (x.T*c*y)[0]==dy*ex-dx*ey
            histories+=1
    full=sp.zeros(n)
    for i in range(n):
        for j in range(i+1,n):
            full+=es(n,j)*es(n,i).T-es(n,i)*es(n,j).T
    w=sp.ones(n,1);z=full*w
    assert list(z)==[2*j-(n-1) for j in range(n)]
    assert (z.T*z)[0]/n==sp.Rational(n*n-1,3)
print(f'PASS {histories} retained-center history commutators and pulled-back wedges; 11 all-pair growth identities')

def add(a,b):
    c=a.copy()
    for i,v in b.items():
        c[i]=c.get(i,F(0))+v
    return {i:v for i,v in c.items() if v}
def scale(a,s):return {i:s*v for i,v in a.items() if s*v}
def sq(a):return sum(v*v for v in a.values())
def K(a):
    r={}
    for j,c in a.items():
        r=add(r,{j+1:c})
        if j>0:r=add(r,{j-1:-c})
    return r
count=0
for l in range(12):
    assert K({2*j:F(1) for j in range(l+1)})=={2*l+1:F(1)}
    for m in range(1,33):
        # Same exact double sum as in the proof, with its multiplicities collected.
        v={2*l+2*k+1:-F(m-k,m) for k in range(m)}
        z=K(v);expected={2*l:F(1),**{2*l+2*j:-F(1,m) for j in range(1,m+1)}}
        assert z==expected
        assert sq(add(z,{2*l:-F(1)}))==F(1,m)
        count+=1
for m in range(1,129):
    w={2*j:F(1) for j in range(m)}
    assert K(w)=={2*m-1:F(1)} and sq(w)==m
for _ in range(200):
    x={i:F(rng.randrange(-7,8),rng.randrange(1,8)) for i in range(24)}
    assert sq(K(x))<=4*sq(x)
print(f'PASS {count} approximate-range witnesses; 12 exact odd-label preimages; 128 gapless packets; 200 exact contraction checks')

def match(a):
    return {i+1 if i%2==0 else i-1:(v if i%2==0 else -v) for i,v in a.items()}
w={0:F(1)}
assert K(match(w))=={0:F(-1),2:F(1)}
assert match(K(w))=={0:F(-1)}
print('PASS adjacent-history skew generator does not commute with the disjoint matching quarter-turn')
# Rational spectral multiplier checks; no eigensolver or unproved interval assertions.
count=0
for t in sorted({F(a,b) for b in range(2,16) for a in range(1,b+1)}):
    s=F(0);c=F(1);z=1-t*t
    for n in range(25):
        s+=c*z**n
        error=1-t*s
        assert 0<=error<=z**(n+1)
        assert (t*error)**2<=F(1,2*n+3)
        c*=F(2*n+1,2*n+2)
        count+=1
print(f'PASS {count} exact rational binomial regularization scalar inequalities')
# Nonorthogonal minimizing example for an odd-rank compression.
J=sp.Matrix([[0,-1],[1,0]]);A=sp.diag(J,sp.Matrix([[0,-2],[sp.Rational(1,2),0]]));P=sp.diag(1,0,0,0)
assert A*A==-sp.eye(4) and A.T*A!=sp.eye(4)
C=A*P-P*A
assert C.T*C==sp.diag(1,1,0,0)
print('PASS nonorthogonal norm-one commutator example (exact)')
# Independent rational projection models for the general exterior memory identity.
checks=0
for n in range(2,7):
    for m in range(1,n):
        for rep in range(2):
            P=sp.diag(*([1]*m+[0]*(n-m)));R=sp.eye(n)-P
            v=sp.Matrix([rng.randrange(1,7) for _ in range(n)]);H=sp.eye(n)-2*v*v.T/(v.T*v)[0]
            j=1+rng.randrange(n-1);Q=H*sp.diag(*([1]*j+[0]*(n-j)))*H.T
            U=(2*P-sp.eye(n))*(2*Q-sp.eye(n))
            M=P*Q*P;A=P*U*P;B=P*U*R;C=R*U*P;D=R*U*R
            assert U.T*U==sp.eye(n) and U-U.T==4*(P*Q-Q*P)
            assert B==-C.T and D*C==C*A and B*C==-4*M*(P-M)
            for k in range(6):
                assert B*D**k*C==-4*M*(P-M)*A**k
                checks+=1
print(f'PASS {checks} exact arbitrary-projection memory identities in rational comparison models')
# Exact actual active-plane coefficients reported in GenesisHaarExteriorReturn.
U=sp.Matrix([[-sp.Rational(1,2),sp.Rational(3,8)],[-2,-sp.Rational(1,2)]])
G=sp.diag(sp.Rational(5,4),sp.Rational(15,64));P=sp.diag(1,0)
assert U.T*G*U==G and U**3==sp.eye(2)
K0=(U-G.inv()*U.T*G)/4
assert K0*K0==-sp.Rational(3,16)*sp.eye(2)
assert U==-sp.eye(2)/2+2*K0
x=es(2,0);a=U*x;b=U*a
assert P*a==P*b and P*U*a==-x/2 and P*U*b==x
assert (a.T*G*a)[0]==(b.T*G*b)[0]==sp.Rational(5,4)
print('PASS active-plane response coefficients, period three, orientation square, equal-invariant exterior sign comparison')
