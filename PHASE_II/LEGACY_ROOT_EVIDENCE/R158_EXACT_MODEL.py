from fractions import Fraction as Q
from random import Random

rng = Random(158)
checks = 0

def check(x):
    global checks
    assert x
    checks += 1

def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(r,x): return tuple(r*a for a in x)
def sub(x,y): return add(x,scale(-1,y))
def dot(x,y): return sum(a*b for a,b in zip(x,y))
def norm(x): return dot(x,x)
def rand(n): return tuple(Q(rng.randrange(-5,6)) for _ in range(n))
def projector(vs,n):
    basis=[]
    for v in vs:
        for u in basis: v=sub(v,scale(dot(u,v)/dot(u,u),u))
        if norm(v): basis.append(v)
    def p(x):
        y=(Q(0),)*n
        for u in basis: y=add(y,scale(dot(u,x)/dot(u,u),u))
        return y
    return p

def reflect(p): return lambda x: sub(scale(2,p(x)),x)
def comp(p,q): return lambda x:p(q(x))
def bracket(p,q): return lambda x:sub(p(q(x)),q(p(x)))
def skew(p,x,y): return dot(p(x),y)==-dot(x,p(y))

for n in range(2,7):
    for _ in range(40):
        P,Qp,R,S=[projector([rand(n) for _ in range(rng.randrange(n+1))],n) for _ in range(4)]
        a,d=reflect(P),reflect(Qp)
        T,U=comp(a,d),comp(d,a)
        K,L,M=bracket(P,Qp),bracket(Qp,R),bracket(R,S)
        x,y=rand(n),rand(n)
        for p in (P,Qp,R,S):
            check(p(p(x))==p(x)); check(dot(p(x),y)==dot(x,p(y)))
        check(a(a(x))==x); check(dot(a(x),a(y))==dot(x,y))
        check(T(U(x))==x); check(U(T(x))==x)
        check(dot(T(x),T(y))==dot(x,y)); check(sub(T(x),U(x))==scale(4,K(x)))
        check((T(x)==U(x))==(norm(K(x))==0)); check((T(T(x))==x)==(norm(K(x))==0))
        check(4*norm(K(x))<=norm(x)); check(norm(K(x))==-dot(x,K(K(x))))
        check(skew(K,x,y)); check(skew(bracket(K,L),x,y))
        check(bracket(K,L)(add(x,y))==add(bracket(K,L)(x),bracket(K,L)(y)))
        jac=add(add(bracket(K,bracket(L,M))(x),bracket(L,bracket(M,K))(x)),bracket(M,bracket(K,L))(x))
        check(norm(jac)==0)
        tx,ty=x,y
        for _ in range(4):
            tx,ty=T(tx),T(ty)
            check(dot(tx,ty)==dot(x,y))
        for _ in range(4): tx=U(tx)
        check(tx==x)
# Optimal universal constant; not a claim about the Omega sector family.
p=projector([(Q(1),Q(0))],2); q=projector([(Q(1),Q(1))],2)
x=(Q(1),Q(0)); k=bracket(p,q)
check(4*norm(k(x))==norm(x)); check(norm(k(x))!=0)
# Orthogonal but non-identical disjoint image projections, nested image projections.
r=projector([(Q(0),Q(1))],2); identity=projector([(Q(1),Q(0)),(Q(0),Q(1))],2)
check(norm(bracket(p,r)(x))==0); check(norm(bracket(p,identity)(x))==0)
print(f'PASS R158 exact rational finite-dimensional model: {checks} assertions; not a proof of Omega-specific classification or Lean elaboration.')
