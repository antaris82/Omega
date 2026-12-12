from fractions import Fraction as F
from itertools import product
import random
count=0

def check(x):
    global count
    assert x
    count+=1

def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mul(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A): return [list(row) for row in zip(*A)]
def mv(A,x): return [sum(a*b for a,b in zip(row,x)) for row in A]
def J(bits):
    n=2*len(bits); A=[[F(0) for _ in range(n)] for _ in range(n)]
    for i,b in enumerate(bits): A[2*i+1][2*i]=F(1 if b else -1); A[2*i][2*i+1]=-A[2*i+1][2*i]
    return A

def G(n,i,j,a,d):
    A=eye(n);A[i][i]=A[j][j]=a;A[i][j]=-d;A[j][i]=d;return A

def circle(t):
    den=(1-t)**2+t*t; return ((1-t)**2-t*t)/den,2*t*(1-t)/den

def mix(v,a,d):
    x,y,z,w=v;return [-a*y-d*z,a*x+d*w,-a*w+d*x,a*z-d*y]

def lifted(v,n):return list(v)+[F(0)]*(n-4)

def stage(s,t,m):
    debt=sum(a!=b for a,b in zip(s[:m],t[:m]))%2==1
    return tuple(t[:m])+ (s[m]!=debt,)+tuple(s[m+1:])

rng=random.Random(327)
for n in (4,6,8):
    base=J((True,)*(n//2));I=eye(n)
    for k in range(17):
        a,d=circle(F(k,16)); rot=G(n,1,2,a,d); T=mul(mul(rot,base),tr(rot))
        check(mul(T,T)==[[-x for x in row] for row in I]);check(mul(tr(T),T)==I)
        for _ in range(20):
            v=[F(rng.randrange(-9,10),rng.randrange(1,10)) for i in range(4)]
            x=lifted(v,n);check(mv(T,x)==lifted(mix(v,a,d),n))
            q=[F(rng.randrange(1,15),rng.randrange(1,15)) for i in range(n)]
            W=lambda A,m:sum(q[i]*q[j]*A[j][i]**2 for i,j in product(range(m),repeat=2))
            for m in range(4,n+1):
                check(W(base,m)-W(T,m)==2*d*d*(q[0]-q[3])*(q[1]-q[2]))
            q=sorted(set(q),reverse=True)
            if len(q)==n:
                check((W(T,4)<W(base,4))==(d!=0))
        # Signed conjugation is a genuine path for mixed as well as uniform signs.
        for bits in product((False,True),repeat=n//2):
            diag=eye(n)
            for l,b in enumerate(bits):diag[2*l+1][2*l+1]=F(1 if b else -1)
            S=mul(mul(diag,T),diag)
            check(mul(S,S)==[[-x for x in row] for row in I]);check(mul(tr(S),S)==I)
            if k==0:check(S==J(bits))
            if k==16:check(S==J(tuple(not b if l<2 else b for l,b in enumerate(bits))))
# Exhaustive finite stage bookkeeping, including a final spare block.
for l in range(1,7):
    for s,t in product(product((False,True),repeat=l),repeat=2):
        s=s+(False,);t=t+(True,)
        check(stage(s,t,0)==s)
        for n in range(l):
            cur,nxt=stage(s,t,n),stage(s,t,n+1)
            debt=sum(a!=b for a,b in zip(s[:n+1],t[:n+1]))%2==1
            check(nxt[:n+1]==t[:n+1]);check(sum(a!=b for a,b in zip(s,nxt))%2==0)
            check(tuple(i for i in range(l+1) if cur[i]!=nxt[i])==((n,n+1) if debt else ()))
# Generic weighted loss algebra, even without the circle relation (residual explicitly kept).
for _ in range(2000):
    a,d,r,s,t,v=[F(rng.randrange(-9,10),rng.randrange(1,10)) for _ in range(6)]
    A=r*s+t*v;B=r*t+s*v
    check(2*A-2*(a*a*A+d*d*B)==2*d*d*(r-v)*(s-t)+2*(1-a*a-d*d)*A)
print(f'PASS {count} exact rational finite-model assertions; not Lean or global Omega')
