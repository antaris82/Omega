from fractions import Fraction as Q
from itertools import product
import random
ncheck=0
def check(x):
    global ncheck
    assert x
    ncheck+=1
def E(x):return sum(a*a for a in x)
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def pair(x,y):return sum(a*b for a,b in zip(x,y))
def cm(z,w):a,b=z;c,d=w;return a*c-b*d,b*c+a*d
def cj(z):return z[0],-z[1]
def J(x):return tuple(t for a,b in zip(x[::2],x[1::2]) for t in (-b,a))
def C(z,x):return tuple(z[0]*a+z[1]*b for a,b in zip(x,J(x)))
def h(x,y):return pair(x,y),pair(J(x),y)
def P(mask,x):return tuple(a if bit else Q(0) for bit,a in zip(mask,x))
def circle(s):return -2*s/(1+s*s),(1-s*s)/(1+s*s)
def plane(z,x,i,j):
    y=list(x);y[i]=z[0]*x[i]-z[1]*x[j];y[j]=z[1]*x[i]+z[0]*x[j];return tuple(y)
r=random.Random(341)
pars=[Q(i,j) for i in range(-5,6) for j in (1,2,3,7)]
for _ in range(500):
    d=r.choice((2,4,6,8,10));x=tuple(Q(r.randint(-8,8),r.randint(1,8)) for i in range(d));y=tuple(Q(r.randint(-8,8),r.randint(1,8)) for i in range(d));s,t=r.choices(pars,k=2);z,w=circle(s),circle(t);v=(r.choice(pars),r.choice(pars));u=(r.choice(pars),r.choice(pars))
    check(C(z,C(cj(z),x))==x);check(C(cj(z),C(z,x))==x)
    check(h(C(v,x),y)==cm(cj(v),h(x,y)));check(h(C(z,x),C(z,y))==h(x,y))
    check(C(v,tuple(-a for a in x))==tuple(-a for a in C(v,x)))
    check(E(sub(C(v,x),C(v,y)))==E(v)*E(sub(x,y)))
    check(sub(C(v,x),C(u,x))==C(sub(v,u),x));check(E(sub(C(v,x),C(u,x)))==E(sub(v,u))*E(x))
    check(E(sub(C(z,x),C(w,x)))<=4*(s-t)**2*E(x));check(C(v,tuple(s*a for a in x))==tuple(s*a for a in C(v,x)))
    bits=tuple(r.choice((False,True)) for i in range(d//2));mask=tuple(a for b in bits for a in (b,b));check(P(mask,C(v,x))==C(v,P(mask,x)))
    check(E(sub(C(z,x),P(mask,C(z,P(mask,x)))))==E(sub(x,P(mask,x))))
    # General compression: arbitrary orthogonal coordinate projection, arbitrary plane rotation.
    mask=tuple(r.choice((False,True)) for i in range(d));i,j=r.sample(range(d),2);px=P(mask,x);tx=plane(z,px,i,j);pt=P(mask,tx)
    check(E(pt)+E(sub(tx,pt))+E(sub(x,px))==E(x));check((E(px)==E(pt))==(tx==pt))
# Explicit lost output despite no input tail; same global isometry.
check(P((True,False),plane((Q(0),Q(1)),(Q(1),Q(0)),0,1))==(0,0))
# Exterior formula from independent direct minimization, incl. same-state zero energy and unequal responses.
for b in range(1,12):
    for _ in range(80):
        u=tuple(Q(r.randint(-8,8),r.randint(1,8)) for i in range(b));p=r.choice(pars);k=abs(r.choice(pars));m=sum(u)/b;c=(sum(u)+k*p)/(b+k)
        q=lambda x:sum((a-x)**2 for a in u)+k*(x-p)**2
        check(q(c)==sum((a-m)**2 for a in u)+b*k/(b+k)*(m-p)**2)
        e=r.choice(pars);check(q(c+e)==q(c)+(b+k)*e*e)
        check((q(c)==sum((a-m)**2 for a in u))==(k==0 or m==p))
    check(Q(b,b+1)>0)
# Counterexample to identifying the G696 series interpretation merely from two shunts in parallel:
# a path length L in parallel with two equal shunts R through a common grounded node.
for L,R in product((Q(1),Q(2),Q(5)),(Q(1,3),Q(1),Q(3))):
    check(1/(1/L+1/(2*R)) < L+2*R)
print('PASS exact rational reference checks',ncheck)
