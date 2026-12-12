from fractions import Fraction as F

c, d, q = F(-3,4), F(7,32), F(7,64)
a, b = 2*d, -c*(1+2*d)
src = ([a,b,-a], [a,-b,-a])

def lag(xs,k): return sum(x*y for x,y in zip(xs,xs[k:]))
def port(xs):
    t = F(0)
    out = []
    for a in xs:
        e, z = c*a+d*t, -2*a+c*t
        assert e*e + q*z*z == a*a + q*t*t
        out.append(e)
        t = z
    return out, t

assert (a,b) == (F(7,16),F(69,64))
assert [x*x for x in src[0]] == [x*x for x in src[1]]
assert [lag(src[0], k) for k in range(4)] == [lag(src[1], k) for k in range(4)]
assert port(src[0])[0][-1] == 0
assert port(src[1])[0][-1] == F(483,512)
for xs in src:
    front, t = port(xs)
    amplitude = d*t
    for k in range(13):
        for m in range(k, k+7):
            evolved, _ = port(xs+[0]*m)
            tail = amplitude*amplitude*c**(2*m-k)/(1-c*c)
            assert lag(evolved,k)+tail == lag(xs,k)
print("PASS: identical complete stationary lag signature, distinct marked slot, 182 exact lag/defect cases")
