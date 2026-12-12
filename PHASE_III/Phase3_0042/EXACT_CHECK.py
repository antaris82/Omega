from fractions import Fraction as Q
from itertools import product
import random
ncheck=0
def check(x):
    global ncheck
    assert x
    ncheck+=1
def E(x,y):return sum(a*b for a,b in zip(x,y))
def add(x,y):return tuple(a+b for a,b in zip(x,y))
def sub(x,y):return tuple(a-b for a,b in zip(x,y))
def scale(a,x):return tuple(a*b for b in x)
def J(x):return tuple(t for a,b in zip(x[::2],x[1::2]) for t in (-b,a))
def C(z,x):return add(scale(z[0],x),scale(z[1],J(x)))
def h(x,y):return (E(x,y),E(J(x),y))
def norm2(z):return E(z,z)
def delta(x,y):return norm2(sub(x,y))
def circle(s):return -2*s/(1+s*s),(1-s*s)/(1+s*s)
def unit(d,i):return tuple(Q(int(j==i)) for j in range(d))
r=random.Random(342);pars=[Q(i,j) for i in range(-4,5) for j in (1,2,3,5)]
for _ in range(600):
    d=r.choice((4,6,8,10));u,v=unit(d,0),unit(d,2)
    a,b=circle(r.choice(pars));A=add(scale(a,u),scale(b,v))
    B=tuple(r.choice(pars) for _ in range(d));X=tuple(r.choice(pars) for _ in range(d))
    z,w=(r.choice(pars),r.choice(pars)),(r.choice(pars),r.choice(pars))
    check(E(A,A)==1)
    check(h(A,C(z,A))==z)
    check(delta(C(z,A),C(w,A))==delta(z,w))
    P=C(h(A,B),A);D=sub(B,P)
    check(h(A,D)==(0,0));check(E(C(z,A),D)==0)
    check(C(h(A,P),A)==P);check(norm2(h(A,B))+norm2(D)==norm2(B))
    check(delta(B,C(z,A))==norm2(D)+delta(P,C(z,A)))
    t=r.choice(pars);i,j=r.sample(range(d),2);e,f=unit(d,i),unit(d,j)
    check(delta(add(X,scale(t,e)),add(X,scale(t,f)))==2*t*t)
    check(delta(add(X,scale(t,e)),X)==t*t)
    check(norm2(h(A,u))<=1)
    phase=circle(r.choice(pars));check(norm2(h(A,C(phase,u)))==norm2(h(A,u)))
# Counterexamples to omitting normalization and to identifying geometric overlap with a fixed reading.
A=(Q(2),Q(0));B=(Q(1),Q(0));z=(Q(1),Q(0))
check(h(A,C(z,A))!=(1,0));check(C(h(A,C(h(A,B),A)),A)!=C(h(A,B),A))
check(norm2(h(A,B))>1)
print(f'PASS exact rational reference checks: {ncheck}')
