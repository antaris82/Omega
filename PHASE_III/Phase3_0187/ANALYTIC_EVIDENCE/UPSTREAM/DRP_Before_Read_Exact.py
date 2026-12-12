from fractions import Fraction as Q

c = Q(-3,4)
d = Q(7,32)
basis = [(Q(1), Q(0)), (Q(0), Q(1))]
basis_inputs = []
checks = 0

def raw(source):
    a,b = source
    es = [c**3*(a+b), c**3*(a-b), -c*(a+b), -c*(a-b)]
    t = Q(0)
    ins = []
    for e in reversed(es):
        ins.insert(0, c*e-d*t)
        t = 2*e+c*t
    assert t == 0
    out = []
    for z in [0,0,*ins]:
        out.insert(0, c*z+d*t)
        t = -2*z+c*t
    assert t == 0 and out == [*reversed(es),0,0]
    return ins, out[:4]

for a,b in basis:
    basis_inputs.append(raw((a,b)))
x,y = [item[1] for item in basis_inputs]
assert x == [Q(3,4),Q(3,4),Q(-27,64),Q(-27,64)]
assert y == [-x[0],x[1],-x[2],x[3]]
assert [w*w for w in x] == [w*w for w in y]
for a in range(-4,5):
    for b in range(-4,5):
        a,b = Q(a,3),Q(b,5)
        ins, out = raw((a,b))
        p,q,r,s = out
        u,v = (p+q)/2,(p-q)/2
        e0,e1 = 2*u*u,2*v*v
        assert (e0,e1) == (Q(9,8)*a*a,Q(9,8)*b*b)
        assert e0+e1+r*r+s*s == sum(z*z for z in ins)
        checks += 1
assert Q(9,8)/Q(3033,2048) == Q(256,337)
print(f"PASS {checks} exact rational source pairs; immediate contrast 9/8; captured fraction 256/337")
