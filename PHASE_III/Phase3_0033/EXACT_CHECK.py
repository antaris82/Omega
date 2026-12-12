#!/usr/bin/env python3
from fractions import Fraction as F
from random import Random
R=Random(330033);count=0

def check(p):
    global count
    assert p
    count+=1

def eps(n):return F(1,2**n)
def mix(a,b,t):return (1-t)*a+t*b
def ball(x,k,y):return x-eps(k)<y<x+eps(k)
for _ in range(6000):
    x=F(R.randint(-500,500),R.randint(1,40));k=R.randrange(11);r=eps(k)
    a=x+r*F(R.randint(-99,99),100);b=x+r*F(R.randint(-99,99),100)
    s=F(R.randrange(101),100);t=F(R.randrange(101),100)
    check(ball(x,k,a) and ball(x,k,b))
    check(mix(a,b,0)==a and mix(a,b,1)==b)
    check(mix(a,a,t)==a)
    check(mix(a,b,t)==a+t*(b-a))
    check(ball(x,k,mix(a,b,s)) and ball(x,k,mix(a,b,t)))
    check(abs(b-a)<=2*r<=2)
    check(mix(a,b,s)-mix(a,b,t)==(s-t)*(b-a))
    check(abs(mix(a,b,s)-mix(a,b,t))<=2*abs(s-t))
    n=R.randrange(12);u=F(R.randint(-100,100),100)*eps(n+1);v=s+u
    if 0<=v<=1:check(abs(mix(a,b,s)-mix(a,b,v))<=eps(n))
    check(ball(x,k,x) and ball(x,k,x+eps(k+1)) and x!=x+eps(k+1))
    c=a+F(R.randint(1,50),100);d=b+F(R.randint(1,50),100)
    check(mix(a,b,t)<mix(c,d,t))
# strict bounds and extrapolation are different statements
check(not ball(F(0),0,mix(F(-1,2),F(1,2),F(2))))
check(not ball(F(0),0,F(1)))
check(abs(mix(F(-9,10),F(9,10),F(1))-mix(F(-9,10),F(9,10),F(0)))>1)
# Rational-centre control: all rational q have a nonzero margin to the irrational cut.
# This checks explicit rational local bounds, not a proof of irrationality or of the chart theorem.
for _ in range(3000):
    q=F(R.randint(0,2000),2000);gap=abs(q*q-F(1,2));check(gap>0)
    k=0
    while 2*eps(k)>=gap:k+=1
    check(2*eps(k)<gap)
    for t in (max(F(0),q-eps(k)),q,min(F(1),q+eps(k))):
        check(abs(t*t-q*q)<=2*eps(k))
        check((t*t<F(1,2))==(q*q<F(1,2)))
check(F(0)**2<F(1,2)<F(1)**2)
print(f'PASS {count} exact rational finite-model assertions')
