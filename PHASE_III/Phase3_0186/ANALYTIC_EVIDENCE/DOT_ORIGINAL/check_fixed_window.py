from fractions import Fraction as Q

c = Q(-3, 4)
d = Q(7, 32)
gain = c * c + 2 * d
pulse = 2 * c * d
quiet = [-gain, pulse, -pulse * c]
bright = [-gain, -pulse, pulse * c]

def step(a, reserve, bank):
    return -2 * a + c * reserve, [c * a + d * reserve] + bank

def load(source):
    reserve, bank = Q(0), []
    for a in [Q(0)] + source:
        reserve, bank = step(a, reserve, bank)
    return reserve, bank

assert gain == 1 and pulse == Q(-21, 64)
assert [x*x for x in quiet] == [x*x for x in bright]
assert sum(x*x for x in quiet) == Q(76561, 65536)
q, qs = load(quiet)
b, bs = load(bright)
assert q == b == Q(9, 8)
assert (qs[0], bs[0]) == (0, Q(-21, 32))
assert q*q*Q(7, 64)+sum(x*x for x in qs)==sum(x*x for x in quiet)
assert b*b*Q(7, 64)+sum(x*x for x in bs)==sum(x*x for x in bright)

tests = 0
for k in range(25):
    tq, tb, eq, eb = q, b, qs, bs
    for age in range(k + 21):
        assert eq[age] == Q(0)
        assert eb[age] == Q(-21, 32)
        if age >= k:
            assert eq[:k] == eb[:k]
            assert sum(x*x for x in eq[:k]) == q*q*Q(7,64)*(1-c**(2*k))*c**(2*(age-k))
            tests += 1
        tq, eq = step(Q(0), tq, eq)
        tb, eb = step(Q(0), tb, eb)
print(f"Verified {tests} exact fixed-window cases; moving contrast = 0 versus -21/32.")
