from fractions import Fraction as F

c, d, q, r = F(-3,4), F(7,32), F(7,64), F(9,16)
srcs = ([16,12,-20,21,-21], [16,12,20,-21,-21])

def emissions(xs):
    t = F(0)
    out = []
    for a in xs:
        out.append(c*a + d*t)
        t = -2*a + c*t
    return out, t

def lag(xs):
    return sum(a*b for a,b in zip(xs,xs[2:]))

for src, lim, reserve, tail in zip(srcs,[352,-352],[F(1008),F(63,4)],[F(21),F(-21,8)]):
    assert lag(src) == lim
    out,t = emissions(src)
    assert q*t*t == reserve and d*t == tail
    assert reserve == tail*tail/(1-r)
    for m in range(2,65):
        b,_ = emissions(src+[0]*m)
        E = sum(x*x for x in b)
        L = lag(b)
        Fval = (E+L)/2
        assert E == 1682-reserve*r**m
        assert L == lim-reserve*r**(m-1)
        assert Fval == F(1682+lim,2)-reserve*(r**m+r**(m-1))/2
assert (1682+352)//2 == 1017 and (1682-352)//2 == 665
print("PASS: fixed lag, norm and positive effect for 126 exact post-exit tests")
