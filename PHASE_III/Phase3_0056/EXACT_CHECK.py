from fractions import Fraction as F
from random import Random
rng=Random(5601)
checks=0
def check(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
# Independent finite-support samples of unilateral shift with true adjoint.
for _ in range(500):
    w=tuple(F(rng.randint(-5,5)) for _ in range(4))
    if not dot(w,w):continue
    w=w+(F(0),F(0));norm=dot(w,w)
    def P(x):return scale(dot(w,x)/norm,w)
    def Q(x):return add(x,scale(-1,P(x)))
    def T(x):return (F(0),)+x[:-1]
    def S(x):return x[1:]+(F(0),)
    x=scale(F(rng.randint(-7,7)),w);y=scale(F(rng.randint(-7,7)),w)
    k=P(S(P(T(y))))
    check(dot(x,k),dot(P(T(x)),P(T(y))))
    check(dot(x,y),dot(x,k)+dot(Q(T(x)),Q(T(y))))
    check(P(S(P(T(x))))==x,P(T(x))==T(x))
    check(S(T(x)),x)
# R3: shift + arbitrary left inverse, not adjoint, exact counterexample.
x=(F(1),F(1),F(0),F(0));w=x
P=lambda y:scale(dot(w,y)/dot(w,w),w)
T=lambda y:(F(0),)+y[:-1]
S=lambda y:(y[1]+3*y[0],y[2],y[3],F(0))
check(S(T(x)),x);check(P(S(P(T(x)))),x);check(P(T(x))==T(x),False)
check(dot(P(T(x)),P(T(x))),F(1,2))
# Exact rational coefficient, telescoping and finite-tail inequalities.
for p in range(2,34):
    k=F(0);z=F(0);upper=F(1,2*p)
    for n in range(96):
        q=p+n;C=F(rng.randint(1,99),rng.randint(1,99))
        d=C*C*(F(1,q-1)-F(1,q));gap=C*(F(1,q+1)-F(1,q))
        a2=F(q-1,4*q*(q+1)**2);a=2*a2
        check(gap*gap/(4*d),a2)
        check(a,F(1,(q+1)**2)-F(1,2*q)+F(1,2*(q+1)))
        check(0<a<=F(1,2*q)-F(1,2*(q+1)),True)
        k+=a;z+=F(1,(q+1)**2)
        check(k+F(1,2*p),z+F(1,2*(q+1)))
        v=k+F(1,2*(q+1));check(v<=upper,True);upper=v
print(f'PASS {checks} exact rational checks; finite-support model and scalar identities only, not Omega or Lean validation')
