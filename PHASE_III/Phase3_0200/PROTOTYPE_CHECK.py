#!/usr/bin/env python3
"""Independent exact finite algebra checks. Not kernel verification or physical validation."""
from fractions import Fraction as Q
from itertools import product
assert __debug__
# Exact even-step cosine and sine coefficient squared (no floating point).
for p in range(2,513):
    l=Q(p-1,p**3); g=l*(1-l); tau2=16*g
    a=1-tau2/2; b2=(1-2*l)**2*tau2
    assert 0<l< Q(1,2) and g>0 and b2>0
    assert a*a+b2==1
    assert p*p*g==(1-Q(1,p))*(1-l)<1
    assert 1-p*p*g <= Q(1,p)+l
    # With y encoded as a rational multiple of sqrt(g), all taps are rational.
    for x,k in product(map(Q,[-2,-1,0,1,2]),repeat=2):
        y2=k*k*g
        # First primitive step multiplier has real 2*l-1 and imag 2*sqrt(g).
        ar=2*l-1
        z1=ar*x-2*k*g
        w1=2*x+ar*k # imaginary coefficient in units sqrt(g)
        z2=ar*z1-2*g*w1
        assert z2==a*x+4*(1-2*l)*k*g
        assert z1*z1+w1*w1*g==x*x+y2
        assert (x*x==0)==(x==0)
        # Separate energy of two branches loses their cross term; coherent sum retains it.
        v=ar*x; d=2*k*g
        assert (v-d)**2-(v+d)**2==-4*v*d
        assert v*v+d*d==v*v+(-d)**2
# Exact delayed phase recovery coefficients at pi/4 and 3pi/4.
# Since these limiting taps are half of (x +/- y)^2, their difference is 2xy.
for x,y in product(map(Q,range(-10,11)),repeat=2):
    first=(x+y)**2/2;second=(x-y)**2/2
    assert first-second==2*x*y
print('PASS exact finite prototype algebra: 511 arities x 25 states; 441 delayed-limit pairs. Not a universal proof.')
