"""Finite rational reference model, not a proof of Lean or Omega semantics."""
from fractions import Fraction as Q
from random import Random
r=Random(47); count=0

def check(p):
    global count
    assert p
    count+=1

def dot(x,y): return sum(a*b for a,b in zip(x,y))
def mul(s,x): return tuple(s*a for a in x)
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def J(x): return tuple(v for a,b in zip(x[::2],x[1::2]) for v in (-b,a))
def S(x,h): return tuple(a*h[i//2] for i,a in enumerate(x))
def F(x,h): return tuple(a*(h[i//2] if i%2 else 1) for i,a in enumerate(x))
def proj(x,p): return mul(dot(p,x),p)
def residual(a,b,h): return dot(b,b)-dot(a,b)**2-dot(S(J(a),h),b)**2

def vector(n): return tuple(Q(r.randint(-6,6),r.randint(1,8)) for _ in range(n))
for _ in range(600):
    n=2*r.randint(2,6); h=[r.choice((-1,1)) for _ in range(n//2)]
    a,x,y=vector(n),vector(n),vector(n); p,q=J(a),S(J(a),h)
    G=lambda x,y: dot(p,x)*dot(p,y)-dot(q,x)*dot(q,y)
    K=lambda y: add(proj(y,p),mul(-1,proj(y,q)))
    check(dot(x,K(y))==G(x,y)); check(dot(K(x),y)==dot(x,K(y)))
    xx=add(mul(dot(p,p),x),mul(-dot(p,x),p))
    yy=add(mul(dot(q,q),x),mul(-dot(q,x),q))
    check(G(xx,y)==-dot(q,xx)*dot(q,y)); check(G(yy,y)==dot(p,yy)*dot(p,y))
    check(dot(F(x,h),F(y,h))==dot(x,y)); check(S(J(F(x,h)),h)==F(J(x),h))
    aa=(Q(3,5),0,Q(4,5),0)+(0,)*(n-4)
    check(residual(F(aa,h),F(y,h),h)==residual(aa,y,[1]*(n//2)))
    xx=add(x,mul(-dot(aa,x),aa))
    check(dot(J(aa),xx)**2+residual(aa,xx,[1]*(n//2))==dot(xx,xx))
for k in range(-20,21):
    s=Q(k,10); a=(1-s*s)/(1+s*s); d=2*s/(1+s*s)
    check(a*a+d*d==1)
    check(1-((1+a)**2+d*d)/4==(1-a)/2)
print(f'PASS {count} exact rational reference-model assertions')
