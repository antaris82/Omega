from fractions import Fraction as Q

k = Q(1, 6)
gram = (
    (1, 0, 0, k/2, -k/2),
    (0, 1, 0, k, 0),
    (0, 0, 1, 0, k),
    (k/2, k, 0, k, 0),
    (-k/2, 0, k, 0, k),
)

def energy(x):
    return sum(x[i]*gram[i][j]*x[j] for i in range(5) for j in range(5))

def reflect(which, x):
    s, a, b, u, v = x
    if which == "P":
        y = (s+k*(u-v)/2, a+k*u, b+k*v, 0, 0)
    elif which == "L":
        y = (0, 0, 0, s/2+a+u, 0)
    else:
        y = (0, 0, 0, 0, -s/2+b+v)
    return tuple(2*t-z for t,z in zip(y,x))

def word(seq, x):
    for letter in seq:
        x = reflect(letter,x)
    return x

def left(x):
    return x[1] + k*x[3]

checks = 0
for i in range(-4, 5):
    for j in range(-4, 5):
        a,b = Q(i,5),Q(j,7)
        x = (Q(0),a,b,Q(0),Q(0))
        forward, reverse = word("RPL",x), word("LPR",x)
        assert left(word("R",x)) == -a and left(word("RP",x)) == -a
        assert left(forward) == (1-2*k)*a - 2*k*k*b
        assert left(reverse) == (1-2*k)*a
        assert energy(forward) == energy(reverse) == energy(x)
        assert word("LPR",forward) == x
        checks += 1
a,b = Q(1,18),Q(2,3)
state = (Q(0),a,b,Q(0),Q(0))
flip = (Q(0),a,-b,Q(0),Q(0))
assert left(word("RPL",state))**2 == 0
assert left(word("RPL",flip))**2 == Q(4,729)
assert left(word("LPR",state))**2 == left(word("LPR",flip))**2 == Q(1,729)
print(f"PASS {checks} exact rational checks on the active source span; witness 0 vs 4/729; reversed order 1/729")
