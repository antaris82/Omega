from fractions import Fraction as Q
from itertools import product
import random
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1
for q in range(2,13):
    beta=Q(1,q); rinf=Q(1,q-1); ginf=q-1
    check((1+rinf)*(1-beta)==1)
    f=Q(q,q*q-1)
    check(f==1/((q+1)/(1+rinf)))
    check((q+1)*f==q*rinf)
    r=Q(0)
    for n in range(13):
        rn=(1-beta**n)*rinf
        check(r==rn)
        nxt=(1+r)*beta; g=1/nxt
        check(beta*g==1/(1+r))
        check(0<=g-ginf<=beta**n)
        check(0<=beta*(g-ginf)<=Q(1,2**n))
        check((q+1)*2*f*(1-beta**n)==2*q*r)
        p=[beta**(i+1) for i in range(n+1)]+[Q(0)]
        err=(1-p[0])**2+sum(q**(i+1)*(p[i]-p[i+1])**2 for i in range(n+1))
        check(err==1-beta+beta**(n+2))
        r=nxt
    for s,t in product([Q(-2),Q(0),Q(1,q),Q(1,q+1),Q(1),Q(3,2)],repeat=2):
        x=s-Q(1,q+1);y=t-Q(1,q+1)
        check((1-s-t)**2+(q-1)*(s*s+t*t)==Q(q-1,q+1)+(x+y)**2+(q-1)*(x*x+y*y))
        check((1-s)**2+(q-1)*s*s==Q(q-1,q)+q*(s-Q(1,q))**2)
# Nested Galerkin: independent exact normal equations, fixed finite examples.
rng=random.Random(72)
for i in range(12):
    A=sp.eye(5)+sp.Matrix(5,5,lambda i,j: rng.randint(-2,2) if i<j else 0)
    X=sp.Matrix([rng.randint(-5,5) for j in range(5)])
    prev=sp.zeros(5,1)
    for k in range(1,6):
        B=A[:,:k]; P=B*(B.T*B).inv()*B.T*X
        check(B.T*(X-P)==sp.zeros(k,1))
        check((P.T*P)[0]==(prev.T*prev)[0]+((P-prev).T*(P-prev))[0])
        check(((P-prev).T*prev)[0]==0)
        check((P.T*P)[0]>=(prev.T*prev)[0]);prev=P
# Formal power-series truncations: exact coefficient laws; no finite-shift isometry claim.
for r in [Q(-3,4),Q(-1,3),Q(0),Q(1,3),Q(2,3)]:
    N=20
    def T(a):return [Q(0)]+a[:-1]
    def add(a,b):return [x+y for x,y in zip(a,b)]
    def sc(k,a):return [k*x for x in a]
    def B(a):return add(a,sc(-r,T(a)))
    def K(a):return add(T(a),sc(-r,a))
    def R(a):return [sum(r**j*a[i-j] for j in range(i+1)) for i in range(N)]
    def U(a):return K(R(a))
    for j in range(5):
        a=[Q(rng.randint(-3,3)) for _ in range(N)]
        check(R(B(a))==a);check(B(R(a))==a)
        check(U(T(a))==T(U(a)));check(U(B(a))==K(a))
    h=[r**j for j in range(N)]
    check(h[1:]==sc(r,h[:-1]))
    # exact infinite geometric scalar pairing <K a,h> = 0 for finite support a
    for j in range(8):check(r**(j+1)-r*r**j==0)
# Equal-depth synchronous chart product: prefix length min, distance max, not sum.
def cp(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y:break
        n+=1
    return n
for a,b in [(1,3),(2,2),(2,3),(3,2)]:
    for n in range(4):
        u=list(product(range(a),repeat=n));v=list(product(range(b),repeat=n))
        w=[tuple(zip(x,y)) for x in u for y in v]
        check(len(set(w))==(a*b)**n)
        for j in range(30):
            x,y=rng.choice(u),rng.choice(v);z,t=rng.choice(u),rng.choice(v)
            p=tuple(zip(x,y));s=tuple(zip(z,t))
            check(cp(p,s)==min(cp(x,z),cp(y,t)))
            check(2*(n-cp(p,s))==max(2*(n-cp(x,z)),2*(n-cp(y,t))))
print(f'PASS {checks} exact assertions; finite algebra/chart models only')
