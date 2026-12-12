from fractions import Fraction as Q

c = Q(-3, 4)
s2 = Q(7, 16)

# Store an e coefficient and residual coefficients in units of s=sqrt(s2).
def step(e, r):
    rc = r.get(0, Q(0))
    next_r = {j + 1: a for j, a in r.items() if j != 0}
    next_r[1] = e + c*rc
    return c*e - s2*rc, next_r

e, r = Q(1), {}
previous = Q(0)
checks = 0

def check(expr):
    global checks
    assert expr
    checks += 1

for n in range(129):
    check(e == c**n)
    check(r == {j: c**(n-j) for j in range(1, n+1)})
    escaped = s2*sum((a*a for a in r.values()), Q(0))
    check(e*e + escaped == 1)
    check(escaped == 1 - c**(2*n))
    if n:
        check(escaped-previous == s2*c**(2*n-2))
    previous = escaped
    # The retained off-diagonal for a balanced pure logical preparation.
    off = e/2
    check((Q(1, 2)+off)*(Q(1, 2)-off) == escaped/4)
    for m in (0, 1, 3, 9):
        check((c**m)*e == c**(n+m))
    e, r = step(e, r)

# Already prepared incoming complement can return in one step.
er, rr = step(Q(0), {0: Q(1)})
check(er == -s2 and rr == {1: c})
check(er*er + s2*sum((a*a for a in rr.values()), Q(0)) == s2)
print(f"{checks} exact rational assertions passed")
