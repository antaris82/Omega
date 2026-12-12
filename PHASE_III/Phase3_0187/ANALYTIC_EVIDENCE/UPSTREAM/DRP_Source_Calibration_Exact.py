from fractions import Fraction as F

c, d = F(-3, 4), F(7, 32)
gain = 2 * (c**2 + c**6)
assert gain == F(3033, 2048)
checks = 0

def train(a, b):
    desired = (c**3*(a+b), c**3*(a-b), -c*(a+b), -c*(a-b))
    t = F(0)
    ins = []
    for e in reversed(desired):
        ins.append(c*e - d*t)
        t = 2*e + c*t
    ins.reverse()
    assert t == 0 and ins[0] == c**2*(a+b)
    return [F(0), *ins, F(0)], desired

def forward(ins):
    t = F(0)
    ys = []
    for a in ins:
        ys.append(c*a + d*t)
        t = -2*a + c*t
    return ys, t

x, _ = train(1, 0)
y, _ = train(0, 1)
assert x == [F(0), F(9,16), F(15,64), F(-57,64), F(-9,16), F(0)]
assert y == [F(0), F(9,16), F(-57,64), F(-15,64), F(9,16), F(0)]
assert sum(a*b for a,b in zip(x,y)) == 0
for i in range(-4, 5):
    for j in range(-4, 5):
        a,b = F(i,3),F(j,5)
        ins, desired = train(a,b)
        assert ins == [a*u+b*v for u,v in zip(x,y)]
        # First active mouth is after the initial zero round; remove the
        # beginning and ending padding slots for the four-impulse recurrence.
        ys,t = forward(ins[1:-1])
        assert t == 0 and tuple(ys) == desired
        slots = [((q+r)/2,(r-q)/2) for q,r in zip(ys[::2],ys[1::2])]
        r0, r1 = [2*sum(cell[k]**2 for cell in slots) for k in range(2)]
        assert (r0,r1) == (gain*a*a,gain*b*b)
        assert r0+r1 == sum(z*z for z in ins)
        checks += 1
print(f"PASS {checks} exact rational source pairs, gain = {gain}")
