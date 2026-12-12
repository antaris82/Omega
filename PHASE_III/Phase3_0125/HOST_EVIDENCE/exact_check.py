from itertools import product
from math import prod

checks = 0


def check(condition):
    global checks
    assert condition
    checks += 1


def mul(x, y):
    a, b, c, d = x
    e, f, g, h = y
    return (a*e-b*f-c*g-d*h, a*f+b*e+c*h-d*g,
            a*g-b*h+c*e+d*f, a*h+b*g-c*f+d*e)


def star(x):
    return (x[0], -x[1], -x[2], -x[3])


def scale(s, q):
    return tuple(s * t for t in q)


def compose(a, b):
    return tuple(x*y for x, y in zip(a,b))


def rd(j):
    return tuple(1 if n < j else -1 for n in range(4))


def rot(q):
    return tuple(mul(q, mul(e, star(q)))[1:] for e in (i,j,k))


ident, i, j, k = tuple(tuple(int(a == b) for a in range(4)) for b in range(4))
minus = scale(-1, ident)
units = {scale(s,x) for s,x in product((1,-1),(ident,i,j,k))}
I = (1,1,1,1)
a, b = rd(2), compose(rd(1),rd(3))
check(rd(1) == (1,-1,-1,-1))
check(a == (1,1,-1,-1))
check(b == (1,-1,-1,1))
check(len({I,a,b,compose(a,b)}) == 4)
check(compose(a,a) == compose(b,b) == I)
prefix = I
prefix_orientation = []
for letter in (1,3,2,3,1,2):
    prefix = compose(rd(letter),prefix)
    check(compose(rd(1),prefix) == compose(prefix,rd(1)))
    prefix_orientation.append(prod(prefix[1:]))
check(prefix == I)
check(prefix_orientation == [-1,1,1,-1,1,1])
for s,t in product((1,-1), repeat=2):
    x,y = scale(s,i),scale(t,k)
    check(rot(x) == ((1,0,0),(0,-1,0),(0,0,-1)))
    check(rot(y) == ((-1,0,0),(0,-1,0),(0,0,1)))
    check(mul(x,x) == mul(y,y) == minus)
    check(mul(x,mul(y,mul(star(x),star(y)))) == minus)
for x,y in product(units,repeat=2):
    check(mul(x,y) in units)
    check(mul(x,star(x)) == ident)
check(len({rot(q) for q in units}) == 4)
for a0,b0,a1,b1,s0,s1 in product((0,1), repeat=6):
    x=scale((-1)**s0,mul(i if a0 else ident,k if b0 else ident))
    y=scale((-1)**s1,mul(i if a1 else ident,k if b1 else ident))
    z=scale((-1)**(s0^s1^(b0*a1)^(a0*a1)^(b0*b1)),
            mul(i if a0^a1 else ident,k if b0^b1 else ident))
    check(mul(x,y) == z)
print(f'{checks} exact integer assertions passed')
