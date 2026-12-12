from fractions import Fraction as Q
from itertools import product
import sympy as sp
checks=0
def check(x):
    global checks
    assert x
    checks+=1
# Scalar radial finite variational equations independently solved by matrix inverse.
for q in range(2,13):
    r=Q(1,q)
    for H in range(9):
        n=H+1
        A=sp.zeros(n); f=sp.zeros(n,1)
        f[0]=1
        for i in range(n):
            A[i,i]=q+1
            if i>0:A[i,i-1]=-1
            if i+1<n:A[i,i+1]=-q
        u=[Q(x) for x in A.inv()*f]+[Q(0)]
        p=[r**(i+1) for i in range(n)]+[Q(0)]
        expected=[(r**(i+1)-r**(H+2))/(1-r**(H+2)) for i in range(n+1)]
        check(u==expected)
        def E(x):return (1-x[0])**2+sum(q**(i+1)*(x[i]-x[i+1])**2 for i in range(n))
        check(E(u)==1-u[0]); check(E(p)==1-r+r**(H+2)); check(E(u)<E(p))
        check(E(u)>1-r)
        check(E(u)-(1-r)==r**(H+2)*(1-r)/(1-r**(H+2)))
        for K in range(H+1,H+5):
            z=[r**(i+1) for i in range(K+1)]+[Q(0)]
            d=[z[i]-(p[i] if i<len(p) else 0) for i in range(len(z))]
            check(d[0]**2+sum(q**(i+1)*(d[i]-d[i+1])**2 for i in range(K+1))==r**(H+2)+r**(K+2))
        g=Q(q,q*q-1)
        for i in range(n):check(g*r**i==q*g*p[i])
# Actual marked gradient coordinates: two centers share one edge, opposite signs.
for q in range(1,21):
    a=sp.Matrix([1]+[-1]+[1]*(q-1)+[0]*q)
    b=sp.Matrix([-1]+[0]*q+[1]*q)
    X=sp.Matrix([1]+[0]*(2*q)); M=a.row_join(b)
    check(M.T*M==sp.Matrix([[q+1,-1],[-1,q+1]]));check(M.T*X==sp.Matrix([1,-1]))
    U=M*(M.T*M).inv()*M.T*X
    check(U==(a-b)/ (q+2));check((U.T*U)[0]==sp.Rational(2,q+2));check(M.T*(X-U)==sp.zeros(2,1))
    check(((X-U).T*(X-U))[0]==sp.Rational(q,q+2))
# Two-sided regular finite depth contexts using finite-side effective conductance.
for q in range(2,11):
    prev=Q(1)
    for H in range(1,12):
        # q branches to a common zero boundary; depth H.
        G=Q(q-1,1)/(1-Q(1,q**H))
        A=sp.Matrix([[1+G,1],[1,1+G]])
        s,t=map(Q,A.inv()*sp.ones(2,1)); E=(1-s-t)**2+G*(s*s+t*t)
        check(s==t==1/(G+2));check(E==G/(G+2));check(E<prev);check(E>Q(q-1,q+1));prev=E
# Same arity, disjoint markings, approaching the single incoming edge.
for q in range(1,15):
    for m in range(1,25):
        avg=[Q(-1)]+[Q(1,m)]*(q*m)
        check(sum(x*x for x in avg[1:])==Q(q,m));check(avg[0]==-1)
print(f'PASS {checks} exact assertions; finite rational models only')
# Cross-Gram of the two one-sided optimal directions; asymmetric contexts too.
for q,p in product(range(2,20),repeat=2):
    a,b=Q(1,q),Q(1,p)
    G=sp.Matrix([[a,a*b],[a*b,b]])
    c,d=map(Q,G.inv()*sp.Matrix([a,b])); captured=a*c+b*d
    assert c==(1-b)/(1-a*b) and d==(1-a)/(1-a*b)
    check(captured==(a+b-2*a*b)/(1-a*b))
    check(captured==1-Q((q-1)*(p-1),q*p-1))
    if q==p:check(captured==Q(2,q+1))
print(f'PASS {checks} total exact assertions, including asymmetric context Gram')
