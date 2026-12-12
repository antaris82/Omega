from fractions import Fraction as F
from itertools import product
count=0
def check(x):
    global count
    assert x
    count+=1
def ident(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return [list(r) for r in zip(*A)]
def neg(A):return [[-v for v in r] for r in A]
def Jmat(n,s=None):
    A=[[F(0) for _ in range(n)] for _ in range(n)]
    for k in range(n//2):
        u=1 if s is None else s[k];A[2*k+1][2*k]=u;A[2*k][2*k+1]=-u
    return A
def Gmat(n,i,j,a,d):
    G=ident(n);G[i][i]=G[j][j]=a;G[i][j]=-d;G[j][i]=d;return G
def circle(t):
    D=(1-t)**2+t*t;return ((1-t)**2-t*t)/D,2*(1-t)*t/D
for n in (4,6,8):
    J=Jmat(n);I=ident(n)
    for i,j in product(range(n),repeat=2):
        if i==j:continue
        for k in range(13):
            a,d=circle(F(k,12));G=Gmat(n,i,j,a,d);H=Gmat(n,i,j,a,-d);T=mm(mm(G,J),H)
            check(a*a+d*d==1);check(tr(G)==H);check(mm(G,H)==I);check(mm(H,G)==I)
            check(tr(T)==neg(T));check(mm(T,T)==neg(I));check(mm(tr(T),T)==I)
            if i//2==j//2:check(T==J)
            if k==0:check(T==J)
            if k==12:check(T==Jmat(n,[(-1 if (i//2==h) != (j//2==h) else 1) for h in range(n//2)]))
            if (i,j)==(1,2):
                Q=[[-F(0),-a,-d,F(0)],[a,F(0),F(0),d],[d,F(0),F(0),-a],[F(0),-d,a,F(0)]]
                check(all(T[r][c]==Q[r][c] for r,c in product(range(4),repeat=2)))
                check(all(T[r][c]==J[r][c] for r,c in product(range(n),repeat=2) if r>=4 or c>=4))
                w=[F(1,(r+1)*(r+2)) for r in range(n)]
                W=lambda A:sum(w[r]*w[c]*A[r][c]**2 for r,c in product(range(n),repeat=2))
                check(W(J)-W(T)==2*d*d*(w[0]-w[3])*(w[1]-w[2]))
                for l in range(7):
                    b,e=circle(F(l,6));U=mm(mm(Gmat(n,1,2,b,e),J),Gmat(n,1,2,b,-e))
                    x=[F(r+1,r+2)*(-1)**r for r in range(n)]
                    check(sum(sum((T[r][c]-U[r][c])*x[c] for c in range(n))**2 for r in range(n))==((a-b)**2+(d-e)**2)*sum(v*v for v in x[:4]))
# Parity reservoir: finite prefixes of arbitrary target signs; one extra block.
for n in range(1,7):
    for s,t in product(product((-1,1),repeat=n),repeat=2):
        s=s+(1,);t=t+(1,);p=0;prev=s
        for m in range(1,n+1):
            p^=int(s[m-1]!=t[m-1]);cur=t[:m]+(s[m]*(-1)**p,)+s[m+1:]
            changed=[k for k in range(n+1) if prev[k]!=cur[k]]
            check(changed in ([],[m-1,m]));check(sum(x!=y for x,y in zip(cur,s))%2==0);check(cur[:m]==t[:m]);prev=cur
print(f'PASS {count} exact rational finite-model assertions; not Lean or global Omega')
