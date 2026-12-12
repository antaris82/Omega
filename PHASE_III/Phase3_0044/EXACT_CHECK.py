from fractions import Fraction as F
from random import Random
from itertools import product
rng=Random(44)
count=0

def check(p):
    global count
    assert p
    count+=1

def add(a,b):return tuple(x+y for x,y in zip(a,b))
def sub(a,b):return tuple(x-y for x,y in zip(a,b))
def sc(s,a):return tuple(s*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def en(a):return dot(a,a)
def J(a):return tuple(v for i in range(0,len(a),2) for v in (-a[i+1],a[i]))
def h(a,b):return dot(a,b),dot(J(a),b)
def C(z,a):return add(sc(z[0],a),sc(z[1],J(a)))
def cm(z,w):return (z[0]*w[0]-z[1]*w[1],z[0]*w[1]+z[1]*w[0])
def P(a,b):return C(h(a,b),a)
def D2(a,b):return en(sub(b,P(a,b)))
def sphere(n):
    x=tuple(F(rng.randint(-6,6),rng.randint(1,8)) for _ in range(n-1))
    r=en(x)
    return ((1-r)/(1+r),)+sc(2/(1+r),x)
def sqrt_triangle(c,a,b):
    return c<=a+b or (c-a-b)**2<=4*a*b

for n in (2,4,6,12):
    for _ in range(250):
        a,b,f=(sphere(n) for _ in range(3))
        z,w=sphere(2),sphere(2)
        q=h(b,f)
        da,db,df=D2(a,b),D2(b,f),D2(a,f)
        check(en(a)==en(b)==en(f)==1)
        check(da==1-en(h(a,b)))
        check(da==D2(b,a))
        check(0<=da<=1)
        check(D2(a,C(z,a))==0)
        check(D2(C(z,a),C(w,b))==da)
        check((da==0)==(b==C(h(a,b),a) and en(h(a,b))==1))
        check(C(q,P(a,b))==C(cm(q,h(a,b)),a))
        check(en(sub(C(q,b),C(q,P(a,b))))==en(q)*da)
        check(en(q)<=1)
        e=en(sub(f,C(q,P(a,b))))
        check(df<=e)
        check(sqrt_triangle(e,db,en(q)*da))
        check(sqrt_triangle(df,da,db))
        check(D2(a,f)==D2(C(z,a),f))
        check(D2(a,f)==D2(a,C(w,f)))
        # Arbitrary B (not normalized) is allowed in line best approximation.
        t=sc(F(3,2),b)
        check(D2(a,t)+en(h(a,t))==en(t))
        check(D2(a,t)<=en(sub(t,C(q,a))))
        # Finite reference model; not a kernel or infinite-carrier check.
    for i,j in product(range(0,n,2),repeat=2):
        a=tuple(F(k==i) for k in range(n)); b=tuple(F(k==j) for k in range(n))
        check(D2(a,b)==int(i!=j))

a=(F(1),F(0),F(0),F(0)); b=(F(4,5),F(0),F(3,5),F(0)); f=(F(7,25),F(0),F(24,25),F(0))
check(D2(a,f)>D2(a,b)+D2(b,f))
check(D2(sc(2,a),a)==9 and D2(a,sc(2,a))==0)
check(D2(a,sc(-1,a))==0 and a!=sc(-1,a))
a=b; b=J(a)
Js=lambda a:tuple(J(a)[k]*(1 if k<2 else -1) for k in range(4))
check(D2(a,b)==0)
check(1-dot(a,b)**2-dot(Js(a),b)**2==F(576,625))
print('PASS exact rational reference assertions',count)
