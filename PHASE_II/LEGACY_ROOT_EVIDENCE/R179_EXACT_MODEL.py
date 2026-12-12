from itertools import product
from collections import Counter
import sympy as s
from R178_EXACT_MODEL import vectors, matrices, inertia

R=s.Rational
checks=0
def ck(h):
    global checks
    assert h
    checks+=1

def build(b,c,d):
    v=(9,);w=v+(0,);x=w+(0,)
    Fs=[[(u[:-1],u[-1])]+[(u,i) for i in range(n)] for u,n in [(v,b),(w,c),(x,d)]]
    E=list(dict.fromkeys(sum(Fs,[]))); n=len(E)
    ops=[]
    for S in Fs:
        diag=s.diag(*[int(e in S) for e in E]);z=s.Matrix([-1 if e==S[0] else 1 if e in S else 0 for e in E])
        ops.append(diag-z*z.T/len(S))
    modes=vectors(b,c,d);modes=modes if c>1 else [modes[0],modes[1],modes[3]]
    W=s.Matrix([[m.get(e,0) for m in modes] for e in E]);G=W.T*W
    return ops,W,G

for b,c,d in product(range(1,5),repeat=3):
    ps,W,G=build(b,c,d);n=W.rows;k=W.cols;I=s.eye(n);Id=s.eye(k);Gi=G.inv();E=W*Gi*W.T
    ck(E*E==E);ck(E.T==E)
    for P in ps:
        ck(P*P==P);ck(P.T==P);ck(E*P*W==P*W)
    for ws in [(R(1,2),R(1,2),R(0)),(R(1,6),R(1,3),R(1,2)),(R(1,3),R(2,3),R(0))]:
        M=sum((w*P for w,P in zip(ws,ps)),s.zeros(n));C=Gi*W.T*M*W;D=(I-E)*M*W
        var=sum((ws[i]*ws[j]*(ps[i]-ps[j])**2 for i in range(3) for j in range(i+1,3)),s.zeros(n))
        ck(M-M*M==var)
        ck(G*(C-C*C)==D.T*D+W.T*var*W)
        T=2*C-Id
        ck(T.T*G*T+4*G*(C-C*C)==G)
        ck(inertia(G*(C-C*C))[1]==0)
        ck(T.nullspace()==(C-R(1,2)*Id).nullspace())
    # An ambient edge projection not respecting W. This tests actual nonzero leakage + variance.
    V=s.zeros(n);V[0,0]=1;M=(ps[1]+V)/2;C=Gi*W.T*M*W;D=(I-E)*M*W
    var=(ps[1]-V)**2/4
    ck(G*(C-C*C)==D.T*D+W.T*var*W)
    ck(inertia(D.T*D)[1]==0);ck(D.T*D!=s.zeros(k))
    ck(W.T*var*W!=s.zeros(k))
    P,Q,Rr=[Gi*W.T*P*W for P in ps]
    if c>1:
        a=R(b,b+1);m=R(c,c+1);z=R(d,d+1);h=R(1,c+1)
        la=a*m;mu=z*m
        for A,B,Cc,Dd in [(0,1,1,0),(0,1,2,3),(1,1,1,1),(2,-1,1,0),(0,-2,3,1),(R(1,3),R(2,3),-1,R(3,2))]:
            y=A-B-Cc-Dd;x=y+2*Cc
            L=y*Id+2*B*P+2*Cc*Q+2*Dd*Rr
            det=(x*y+2*B*((1-la)*x+la*y))*(x*y+2*Dd*((1-mu)*x+mu*y))-4*B*Dd*a*z*h*h*(y-x)**2
            ck(L.det()==det)
        for t in [R(0),R(1,4),R(1,2),R(3,4),R(1)]:
            L=(1-t)*(2*P-Id)+t*(2*Q-Id)
            assert G*L==(G*L).T
            ck(inertia(G*L)==((1,3,0) if t<R(1,2) else (1,2,1) if t==R(1,2) else (2,2,0)))
            x=s.symbols('x');p=(x+1)*(x-(2*t-1))*(x*x-(1-4*t*(1-t)*(1-la)))
            ck(s.expand(L.charpoly(x).as_expr()-p)==0)

# Actual R178 finite trace evaluation: mixes of compressed unbounded-sector projectors.
# Only H is computed, not the ambient cross pair between projected sector outputs.
counts=Counter()
for b,c,d in product(range(1,4),repeat=3):
    G,H1,T1=matrices(b,c,d,2);G2,H2,T2=matrices(b,c,d,3);ck(G==G2);Gi=G.inv();Id=s.eye(G.rows)
    for t in [R(0),R(1,3),R(1,2),R(2,3),R(1)]:
        H=t*H1+(1-t)*H2;C=Gi*H;T=2*C-Id;K=H-H*Gi*H
        ck(T.T*G*T+4*K==G);ck(inertia(K)[1]==0)
        ck((G*T).nullspace()==(C-Id/2).nullspace());counts[inertia(G*T)]+=1
G,H,T=matrices(4,1,5,2);C=G.inv()*H
ck(C.eigenvals()=={R(0):1,R(1,2):1,R(3,16):1})
N=s.Matrix([R(5,6),0,1]);ck(T*N==s.zeros(3,1));ck((H-H*G.inv()*H)*N==G*N/4)
# Actual shell principal angles, complex phase and pair identity.
for a,b,c,d in product(range(-2,3),repeat=4):
    J=s.Matrix([[0,-1],[1,0]]);S=s.diag(1,-1);F=J*S;U=s.Matrix([a,b]);V=s.Matrix([c,d]);g=lambda u,v:(u.T*(S+s.I*F)*v)[0]
    ck(s.expand(g(U,V)-(a+s.I*b)*(c+s.I*d))==0)
    ck(s.expand(g(J*U,V)-s.I*g(U,V))==0)
    ck((J*U).dot(J*V)==U.dot(V))
# External complex congruence; rational unit phases, including endpoints.
ps,W,G=build(2,3,2);P=ps[0];I=s.eye(P.rows)
for q in [1,s.I,-1,-s.I,R(3,5)+s.I*R(4,5),R(5,13)+s.I*R(12,13)]:
    D=I-P+q*P
    zero=lambda A:A.applyfunc(s.expand)==s.zeros(A.rows,A.cols)
    ck(zero(D.T*D-(I-P+q*q*P)));ck(zero(D*(I-P+s.conjugate(q)*P)-I))
    ck(zero(D.conjugate().T*D-I))
# Explicit direct-sum dilation with rational unit pair.
r=R(3,5);z=R(4,5);P,Q=ps[:2];n=P.rows;I=s.eye(n);L=(r*I).col_join(z*I);B=s.diag(P,Q);M=r*r*P+z*z*Q
ck(L.T*L==I);ck(B*B==B);ck(L.T*B*L==M)
print('R179 EXACT PASS',checks,'assertions; 64 finite three-shell charts, 135 infinite-sector compression mixtures; R178 half-mode verified')
print('Mixed sector inertias (sample only):',dict(counts))
# exact examples of all signatures with variable alpha, fixed actual shell response combination
ps,W,G=build(2,3,2);P,Q,Rr=[G.inv()*W.T*P*W for P in ps];I=s.eye(4);base=(2*P-I)+2*(2*Q-I)+3*(2*Rr-I)
examples={}
for j in range(-32,33):
    a=R(j,4);sign=inertia(G*(a*I+base));examples.setdefault(sign,a)
print('Pencil samples fixed beta,gamma,delta=(1,2,3):',examples)
