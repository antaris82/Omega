from fractions import Fraction as Q
from itertools import product

t0=Q(1,288)
bound=4*t0*Q(187,864)/5
assert bound==Q(187,311040)>0
assert Q(1,4)+Q(3,4)==1 and Q(1,4)-Q(3,4)==-Q(1,2)
assert 2*t0*144==1
for t,b,c in product([t0,Q(1,5),Q(7,11)],range(-9,10),range(-8,9)):
    D=lambda k: -2*k*b+2*k*k*c
    assert (4*D(t)-D(2*t))/5==-4*t*b/5
s0=20*144**2
assert Q(187,864)>Q(1,5)
assert Q(2*144**2,s0)<=Q(1,10)
print(f"PASS: exact two-scale cancellation, normalized pair, and contrast bound {bound}.")
