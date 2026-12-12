from fractions import Fraction as F
from itertools import product
from random import Random

checks=0
def check(x):
    global checks
    assert x
    checks+=1

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(c,x): return tuple(c*a for a in x)
def sub(x,y): return add(x,scale(-1,y))
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def projector(vs,n):
    basis=[]
    for v in vs:
        for u in basis: v=sub(v,scale(dot(u,v)/dot(u,u),u))
        if dot(v,v): basis.append(v)
    def p(x):
        y=(F(0),)*n
        for u in basis: y=add(y,scale(dot(u,x)/dot(u,u),u))
        return y
    return p
rng=Random(159)
for n in range(2,7):
    for _ in range(40):
        rand=lambda:tuple(F(rng.randrange(-5,6)) for _ in range(n))
        P,Q=[projector([rand() for i in range(rng.randrange(n+1))],n) for j in range(2)]
        H=lambda x:P(Q(P(x)))
        K=lambda x:sub(P(Q(x)),Q(P(x)))
        x,y=rand(),rand()
        check(dot(x,H(y))==dot(H(x),y))
        check(dot(x,H(x))==dot(Q(P(x)),Q(P(x))))
        check(0<=dot(x,H(x))<=dot(x,x))
        u=P(x)
        check(K(K(u))==sub(H(H(u)),H(u)))
        check(dot(K(u),K(u))==dot(u,sub(H(u),H(H(u)))))
        check((H(H(u))==H(u))==(not any(K(u))))
# Exact two-dimensional fibers over rationals, using normalized rational Pythagorean coordinates.
for m in range(2,30):
    c,s=F(m*m-1,m*m+1),F(2*m,m*m+1)
    L=c*c; d=L*(1-L); r=1/(c*s)
    P=projector([(F(1),F(0))],2);Q=projector([(c,s)],2)
    K=lambda x:sub(P(Q(x)),Q(P(x)))
    u=(F(1),F(0)); z=sub(Q(u),scale(L,u)); J=lambda x:scale(r,K(x))
    S=lambda x:sub(scale(2,P(x)),x); E=lambda x:J(S(x))
    check(P(Q(u))==scale(L,u));check(P(z)==(F(0),F(0)))
    check(K(u)==scale(-1,z));check(K(z)==scale(d,u))
    check(dot(z,z)==d*dot(u,u));check(J(J(u))==scale(-1,u))
    for x,y in [(F(2),F(-3)),(F(m),F(1,m))]:
        w=add(scale(x,u),scale(y,J(u)))
        check(J(w)==add(scale(-y,u),scale(x,J(u))))
        check(S(w)==add(scale(x,u),scale(-y,J(u))))
        check(E(E(w))==w);check(S(E(w))==scale(-1,E(S(w))))
        check(dot(J(w),J(w))==dot(w,w))
# Concrete geometry from R157. Words here are in outward order, not Lean's reversed encoding.
# W(v)=3/2 and W at the last binary vertex has value 2-2^{-(n+1)}.
def last_binary(w):
    for n,c in enumerate(w):
        if c==2:return n
    return len(w)
def wval(w): return 2-F(1,2**(last_binary(w)+1))
# Radial correction on the selected ternary tree, zero outside its edge support after gauge.
def yval(w): return wval(w)+F(1,4*3**len(w))
for H in range(7):
    for w in product(range(3),repeat=H):
        children=[w+(i,) for i in range(3)]
        if not w:
            check(sum(yval(v) for v in children)==3*yval(w))
        else:
            check(yval(w[:-1])+sum(yval(v) for v in children)==4*yval(w))
        check(abs(yval(w)-wval(w))==F(1,4*3**H))
# Independent exact Schur elimination on finite ternary trees: boundary prescribed by W, free root.
# Finite solutions must equal W plus the explicit radial correction vanishing at cut H.
for H in range(1,7):
    affine={w:(F(0),wval(w)) for w in product(range(3),repeat=H)}
    for n in range(H-1,0,-1):
        for w in product(range(3),repeat=n):
            cs=[affine[w+(i,)] for i in range(3)]
            den=4-sum(c for c,b in cs)
            affine[w]=(1/den,sum(b for c,b in cs)/den)
    cs=[affine[(i,)] for i in range(3)]
    sol={():sum(b for c,b in cs)/(3-sum(c for c,b in cs))}
    for n in range(1,H+1):
        for w in product(range(3),repeat=n):
            c,b=affine[w];sol[w]=c*sol[w[:-1]]+b
    for w,val in sol.items():
        check(val==wval(w)+F(1,4)*(F(1,3**len(w))-F(1,3**H)))
# Explicit finite harmonic Haar codes. Along every end the residual is at most 2^{-(N+2)}.
def m(n): return 2-F(1,2**(n+2))
def amp(n): return F(1,2**(n+3))
def haarval(w,N):
    y=m(0)
    for n in range(min(N,len(w))):
        if any(c==2 for c in w[:n]): break
        a=amp(n)*(1 if w[n]<2 else -2)
        y+=a*(1-F(1,3**(len(w)-n)))
    return y
def trace(w,N):
    n=last_binary(w)
    return wval(w) if n<N else m(N)
for N in range(1,7):
    e=sum(2**n*4*amp(n)**2 for n in range(N))
    check(e==F(1,8)*(1-F(1,2**N)))
    check((m(N)-m(0))/2==e)
    check(F(1,8)-e==F(1,2**(N+3)))
    for w in product(range(3),repeat=N):
        check(abs(trace(w,N)-wval(w))<=F(1,2**(N+2)))
        check(abs(haarval(w,N)-yval(w))==0)
    # root and all vertices above depth N agree with the infinite radial formula
    for n in range(N):
        for w in product(range(3),repeat=n):
            check(haarval(w,N)==yval(w))
# Root mode W has total energy 1; its compressed angular multiplier from the trace is 1/8.
# K^2 eigenvalue would be -7/64 and tr(T)=-3/2. Exact trace recurrence proves no finite order algebraically.
lam=F(1,8);delta=lam*(1-lam);tr=4*lam-2
check(delta==F(7,64));check(tr==F(-3,2))
t0,t1=F(2),tr
for n in range(1,101):
    check(t1.denominator==2**n);check(t1!=2)
    t0,t1=t1,tr*t1-t0
print('PASS R159 exact models:',checks,'assertions; finite tests are not a Lean proof or an infinite spectrum certification.')
