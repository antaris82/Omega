import sympy as S
import random
r=random.Random(66); nchecks=0
def ck(x):
    global nchecks
    assert x
    nchecks+=1
for b in range(1,9):
    I=S.eye(b); e=S.ones(b,1); J=e*e.T
    D=(-e).row_join(I); G=D*D.T; H=G.inv(); Q=J/b; P=I-Q
    ck(G==I+J); ck(H==I-J/(b+1))
    T=D.T*H; ck(D*T==I);ck(S.ones(1,b+1)*T==S.zeros(1,b)); ck(T.T*T==H)
    Qnode=T*Q*D; Pnode=T*P*D
    ck(Qnode.T==Qnode);ck(Pnode.T==Pnode)
    ck(T.T*(Qnode-Pnode)*T==H-2*P)
    ck((H-2*P)*e==e/(b+1)); ck(P*H==P)
    for g in [S.Rational(0),S.Rational(1,5),S.Rational(1,2),S.Rational(1),S.Rational(2),S.Rational(7)]:
        # Actual Laplacian of retained parent p, eliminated center t, b leaves.
        L=S.zeros(b+2)
        for i,j,c in [(0,1,g)]+[(1,k,S.Integer(1)) for k in range(2,b+2)]:
            v=S.zeros(b+2,1);v[i]=1;v[j]=-1; L+=c*v*v.T
        A=L[2:,2:]-L[2:,1:2]*L[1:2,2:]/L[1,1]
        ck(A==I-J/(b+g)); ck(A==P+g/(b+g)*Q)
        ck(A*e==g/(b+g)*e); ck(A*P==P)
    # Full two-star network, retaining parent and all its other children.
    L=S.zeros(2*b+1)
    for i,j in [(0,k) for k in range(1,b+1)]+[(1,k) for k in range(b+1,2*b+1)]:
        v=S.zeros(2*b+1,1);v[i]=1;v[j]=-1; L+=v*v.T
    A=L[b+1:,b+1:]-L[b+1:,1:2]*L[1:2,b+1:]/L[1,1]
    ck(A==H)
for b in range(1,6):
    for trial in range(6):
        X=S.Matrix(b,b,lambda i,j:r.randrange(-3,4)); A=X.T*X+S.eye(b)
        u=S.Matrix(b,1,lambda i,j:r.randrange(-3,4)); c=S.Rational(r.randrange(1,6),3)
        M=A.inv();N=(A+c*u*u.T).inv();D=M-N
        v=M*u;d=c/(1+c*(u.T*v)[0]);ck(D==d*v*v.T)
        R=S.zeros(b)
        for k in range(1,6):
            R=M*R+D*N**(k-1)
            ck(M**k-N**k==R)
            ck(S.trace(R)==d*sum((v.T*N**j*M**(k-1-j)*v)[0] for j in range(k)))
            def rec(A,k):
                if k==0:return S.Integer(0)
                B=N**(k-1)
                return rec(A*M,k-1)+d*sum((A*v)[i]*(v.T*B)[i] for i in range(b))
            ck(rec(S.eye(b),k)==S.trace(R))
print('PASS exact model checks',nchecks)
