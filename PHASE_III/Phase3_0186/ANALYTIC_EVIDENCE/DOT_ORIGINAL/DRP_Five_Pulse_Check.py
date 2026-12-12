from fractions import Fraction as F

c, d, q = F(-3,4), F(7,32), F(7,64)
quiet = [16,12,-20,21,-21]
bright = [16,12,20,-21,-21]

def run(xs):
    t = F(0)
    out, reserve = [], [F(0)]
    for a in xs:
        e, r = c*a + d*t, -2*a + c*t
        assert e*e + q*r*r == a*a + q*t*t
        out.append(e)
        reserve.append(q*r*r)
        t = r
    return out, reserve

assert sum(a*b for a,b in zip(quiet,bright)) == 0
assert [x*x for x in quiet] == [x*x for x in bright]
e0, r0 = run(quiet)
e1, r1 = run(bright)
assert e0 == [-12,-16,15,-7,0]
assert e1 == [-12,-16,-15,7,F(63,2)]
assert r0[2] == r1[2] == 0
assert r0[4] == r1[4] == 567
assert r0[5] == 1008 and r1[5] == F(63,4)
for n in range(1,33):
    v0, _ = run(quiet + [0]*(n-1))
    v1, _ = run(bright + [0]*(n-1))
    assert sum(e*e for e in v1) - sum(e*e for e in v0) == F(3969,4)*F(9,16)**(n-1)
print("PASS: orthogonality, neutral active prefix, exact endpoint, balance and 32 no-inlet contrasts")
