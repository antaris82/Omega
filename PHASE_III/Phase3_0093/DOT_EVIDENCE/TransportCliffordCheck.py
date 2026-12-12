from fractions import Fraction as Q
from itertools import product
from math import isqrt

count=0
def eq(a,b):
    global count
    assert a==b,(a,b)
    count+=1
I=((Q(1),Q(0)),(Q(0),Q(1)))
Z=tuple(tuple(Q(0) for _ in row) for row in I)
def add(A,B): return tuple(tuple(x+y for x,y in zip(a,b)) for a,b in zip(A,B))
def mul(A,B): return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*B)) for row in A)
def transpose(A): return tuple(zip(*A))
def sc(k,A): return tuple(tuple(k*x for x in row) for row in A)
def sub(A,B): return add(A,sc(-1,B))
def inv(A):
    (a,b),(c,d)=A
    return sc(1/(a*d-b*c),((d,-b),(-c,a)))
def comm(A,B): return sub(mul(A,B),mul(B,A))
Gamma=((Q(1),Q(0)),(Q(0),Q(-1)))
P=((Q(1),Q(0)),(Q(0),Q(0)))

def proj(T,u):
    row=mul((u,),T)[0]
    return sc(1/sum(x*y for x,y in zip(u,row)),tuple(tuple(x*y for y in row) for x in u))
def real_square(x): return x>=0 and isqrt(x.numerator)**2==x.numerator and isqrt(x.denominator)**2==x.denominator
def step(lam,h):
    s=h*h*lam/4
    return sc(1/(1+s),((1-s,-h*lam),(h,1-s)))
def plane(T,U,s):
    R=mul(sub(sc(2,P),I),sub(sc(2,U),I))
    D=mul(sub(P,U),sub(P,U)); C=comm(P,U)
    eq(R,add(sub(I,sc(2,D)),sc(2,C)))
    eq(comm(C,D),Z)
    eq(mul(C,C),sc(-1,mul(D,sub(I,D))))
    W=mul(sub(R,I),inv(add(R,I)))
    eq(W,mul(C,inv(sub(I,D))))
    eq(mul(W,W),sc(-s,I))
    eq(add(mul(transpose(W),T),mul(T,W)),Z)
    a=1/(1+s)
    eq(add(sc(a*a,I),sc(s*a*a,I)),sc(a,I))
    return R,W

def intertwine(T,R,W,s,lam,h):
    k=h/2
    eq(k*k*lam,s)
    e=(Q(1),Q(0))
    f=sc(1/k,W)
    U=tuple(zip(e,(f[0][0],f[1][0])))
    R2=step(lam,h)
    eq(mul(R,U),mul(U,R2))
    eq(mul(transpose(U),mul(T,U)),((Q(1),Q(0)),(Q(0),lam)))

for b in range(1,90):
    T=((Q(1),Q(0)),(Q(0),Q(b)))
    R,W=plane(T,proj(T,(Q(b),Q(1))),Q(1,b))
    eq(real_square(Q(b,b+1)),False)
    if b<2: continue
    for n in range(12):
        lam=Q((b-1)*b**n)
        s=Q(1,b)
        k2=s/lam
        okay=real_square(k2)
        eq(okay, (isqrt(b-1)**2==b-1 and n%2==1))
        if okay:
            h=Q(2*isqrt(k2.numerator),isqrt(k2.denominator))
            intertwine(T,R,W,s,lam,h)
    if b==2: intertwine(T,R,W,Q(1,2),Q(2),Q(1))
T=((Q(1),Q(0)),(Q(0),Q(7)))
R,W=plane(T,proj(T,(Q(1),Q(1))),Q(7))
intertwine(T,R,W,Q(7),Q(7),Q(2))
eq(real_square(Q(1,8)),False)

for q,n in product(range(2,20),range(12)):
    a=Q((q-1)*q**n)
    E=((Q(1),Q(0)),(Q(0),a))
    g=mul(E,Gamma)
    D=((Q(0),a),(Q(1),Q(0)))
    B=mul(D,Gamma)
    eq(mul(D,D),sc(a,I))
    eq(mul(B,B),sc(-a,I))
    eq(add(mul(D,B),mul(B,D)),Z)
    eq(comm(D,B),sc(2*a,Gamma))
    eq(add(mul(transpose(D),g),mul(g,D)),Z)
    eq(add(mul(transpose(B),E),mul(E,B)),Z)
    eq(mul(transpose(D),E),mul(E,D))
    assert add(mul(transpose(B),g),mul(g,B))!=Z

print(f'{count} exact checks of reflection, Cayley, wave matching, spin obstruction and graded brackets')
