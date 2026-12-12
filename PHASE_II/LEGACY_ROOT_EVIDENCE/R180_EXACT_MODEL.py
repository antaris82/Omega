"""Exact rational finite models; not Lean kernel tests."""
from itertools import product
from random import Random
from collections import Counter
import sympy as s
from R178_EXACT_MODEL import vectors,inertia
rng=Random(180); checks=0; counts=Counter()
def ck(x):
    global checks
    assert x
    checks+=1
def pair(P,Q,G):
    n=P.rows; I=s.eye(n); A=P-Q; Z=P+Q-I
    ck(A*Z+Z*A==s.zeros(n));ck(A*A+Z*Z==I)
    N1=(P-I).col_join(Q).nullspace();N2=(Q-I).col_join(P).nullspace()
    H=s.Matrix.hstack(*(N1+N2)) if N1+N2 else s.zeros(n,0)
    ck(H.cols==len(Z.nullspace()));ck(Z*H==s.zeros(n,H.cols));ck(H.rank()==H.cols)
    for u,v in product(N1,N2):ck((u.T*G*v)[0]==0)
    for t in map(s.Rational,[-2,0,'1/3','1/2','4/5',1,'3/2']):
        T=2*(t*P+(1-t)*Q)-I
        ck(T.T*G*T==Z.T*G*Z+(2*t-1)**2*A.T*G*A)
        if t!=s.Rational(1,2):ck(T.det()!=0)
    return H.cols
for _ in range(6):
    n=5;I=s.eye(n);ops=[]
    for _ in range(3):
        r=rng.randint(0,n)
        while True:
            U=s.Matrix(n,r,lambda i,j:rng.randint(-3,3))
            if U.rank()==r:break
        ops.append(U*(U.T*U).inv()*U.T if r else s.zeros(n))
    P,Q,R=ops;pair(P,Q,I)
    for t,u in [(s.Rational(1,3),s.Rational(2,5)),(s.S.Zero,s.S.One),(s.Rational(1,2),s.Rational(1,2))]:
        B=u*Q+(1-u)*R;M=t*P+(1-t)*B;D=lambda X:X-X.T*X
        ck(D(M)==t*D(P)+(1-t)*D(B)+t*(1-t)*(P-B).T*(P-B))
        w=[t,(1-t)*u,(1-t)*(1-u)]
        ck(D(M)==sum((w[i]*w[j]*(ops[i]-ops[j]).T*(ops[i]-ops[j]) for i in range(3) for j in range(i+1,3)),s.zeros(n)))
        ck(inertia(D(M))[1]==0)
        E=R;C=E*M*E;leak=(I-E)*M*E;ck(E*D(M)*E+leak.T*leak==C-C*C)
    for q,r in [(s.I,(3+4*s.I)/5),(-s.S.One,(5+12*s.I)/13)]:
        D=lambda z:I-P+z*P
        ck((D(q)*D(r)-D(q*r)).applyfunc(s.expand)==s.zeros(n));ck((D(q)*D(s.conjugate(q))).applyfunc(s.expand)==I)
        ck((D(r).T*D(r)-(I-P+r*r*P)).applyfunc(s.expand)==s.zeros(n))
for b,c,d in product(range(1,4),repeat=3):
    V=vectors(b,c,d);V=V if c>1 else [V[0],V[1],V[3]]
    g=s.Matrix([[sum(v.get(e,0)*w.get(e,0) for e in set(v)|set(w)) for w in V] for v in V]);n=g.rows
    a,m,z=[s.Rational(j,j+1) for j in (b,c,d)];h=s.Rational(1,c+1)
    if c>1:
        P=s.Matrix([[1,m,h,0],[0,0,0,0],[0,0,0,0],[0,0,0,0]])
        Q=s.Matrix([[0,0,0,0],[a,1,0,0],[0,0,1,z],[0,0,0,0]])
        R=s.Matrix([[0,0,0,0],[0,0,0,0],[0,0,0,0],[0,h,m,1]])
    else:
        P=s.Matrix([[1,m,0],[0,0,0],[0,0,0]]);Q=s.Matrix([[0,0,0],[a,1,z],[0,0,0]]);R=s.Matrix([[0,0,0],[0,0,0],[0,h,1]])
    for M in [P,Q,R]:ck(M*M==M);ck(M.T*g==g*M)
    counts[(n,pair(P,Q,g))]+=1
    L=s.Matrix(n,n,lambda i,j:s.Symbol(f'l{i}_{j}'));eq=list(L.T*g+g*L)
    for M in [P,Q,R]:eq.extend(list(L*M-M*L))
    coeff,_=s.linear_eq_to_matrix(eq,list(L));ck(coeff.rank()==n*n)
    if c>1:
        K=s.Matrix([[a*a*m,a*z*h],[a*z*h,z*z*m]]);G0=s.diag(a,z)
        ck(inertia(K)==(2,0,0));ck(inertia(G0-K)==(2,0,0))
        def add(u,v):return tuple(a+b for a,b in zip(u,v))
        def sub(u,v):return tuple(a-b for a,b in zip(u,v))
        def sign2(x):return (2,0,0) if x>0 else (0,2,0) if x<0 else (0,0,2)
        for beta,delta,x,y in [(1,3,2,-1),(1,-1,0,2),(0,2,3,0),(-2,0,-1,2),(0,0,0,0),(1,1,-2,-2)]:
            L=x*Q+y*(s.eye(n)-Q)+2*beta*P+2*delta*R;actual=inertia(g*L);D=s.diag(2*beta/a,2*delta/z)
            if x==0:pred=add(inertia(D),sign2(y))
            elif y==0:pred=add(inertia(D),sign2(x))
            else:
                ids=[i for i in range(2) if D[i,i]!=0];base=add(sign2(x),sign2(y))
                if not ids:pred=base
                else:
                    D1=D.extract(ids,ids);V0=(G0/y+(s.Rational(1,x)-s.Rational(1,y))*K).extract(ids,ids)
                    pred=sub(add(base,inertia(-D1.inv()-V0)),inertia(-D1.inv()))
            ck(actual==pred)
for n in (3,4):
    for r in range(n+1):
        m=n-r;G=s.diag(*([1]*m+[0]*r));L=s.Matrix(n,n,lambda i,j:s.Symbol(f'd{i}_{j}'))
        E,_=s.linear_eq_to_matrix(list(G*L+L.T*G),list(L));N=E.nullspace();ck(len(N)==m*(m-1)//2+r*m+r*r)
        for v in N:ck(s.Matrix(n,n,list(v))[:m,m:]==s.zeros(m,r))
print('R180 exact model PASS',checks,'assertions; marked (dimension,half-nullity)',dict(counts))
