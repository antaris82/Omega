from fractions import Fraction as F

c, d, q = F(-3, 4), F(7, 32), F(7, 64)

def run(pulses):
    t = F(0)
    history = []
    for a in map(F, pulses):
        e, next_t = c*a + d*t, -2*a + c*t
        assert e*e + q*next_t*next_t == a*a + q*t*t
        history.append((e, q*t*t, q*next_t*next_t))
        t = next_t
    return history

def check_pair(left, right):
    assert [a*a for a in left] == [a*a for a in right]
    assert sum(a*b for a, b in zip(left, right)) == 0
    x, y = run(left), run(right)
    assert [e*e for e, _, _ in x[:-1]] == [e*e for e, _, _ in y[:-1]]
    assert x[-1][1] == y[-1][1]
    return x[-1], y[-1]

assert check_pair([1, 1], [-1, 1]) == (
    (F(-19,16), F(7,16), F(7,256)),
    (F(-5,16), F(7,16), F(343,256)),
)
prefix = [120,90,28,21,8,6]
left = prefix + [-180,105,-140]
right = prefix + [180,-105,-140]
assert check_pair(left, right) == (
    (0,25200,44800), (210,25200,700)
)
assert all(run(prefix)[i][2] == 0 for i in [1,3,5])
print("PASS: orthogonal two-pulse and nine-pulse source witnesses")
