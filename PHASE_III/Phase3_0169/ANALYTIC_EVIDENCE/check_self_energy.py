from fractions import Fraction as Q
from itertools import product

for d,r,t,f,y,z in product(range(3), repeat=6):
    rr=f-(d+r)*y
    rt=f-(d+t)*z
    assert y*f-f*z == (t-r)*y*z+y*rt-rr*z

for n in range(1,30):
    s=Q(1,16**n)
    d=Q(1,16**n)
    term=Q(1,4**n)*s/(d+s)
    assert term==Q(1,2*4**n)
    assert term/s==Q(4**n,2)
    assert Q(1,3)-sum((Q(1,4**k) for k in range(1,n)),Q(0))==Q(4,3*4**n)
    assert Q(1,3)-Q(1,3)/(1+s)==s/(3*(1+s))

for d,s in product([Q(0),Q(1,7),Q(1),Q(144)], [Q(1,13),Q(1),Q(9)]):
    assert d/(d+s)**2 <= 1/(4*s)
    expected=1/(d+s)
    r=Q(1)
    y=Q(0)
    h=1/(144+s)
    for _ in range(9):
        y+=h*r
        r*=1-h*(d+s)
        assert (d+s)*y+r==1
        assert abs(expected-y)<=r/s
print("PASS: exact residual signs, finite static value with divergent slope, and positive-shift iteration bounds.")
