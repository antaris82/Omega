from fractions import Fraction as Q
from random import Random

def dot(x, y):
    return sum(a*y.get(k, 0) for k, a in x.items())

def projector(v):
    norm = dot(v, v)
    return lambda x, y: dot(x, v)*dot(y, v)/norm

def trajectory(n, a, b, ref):
    return {n: -a, n+1: b, n+2: a, ref: Q(1)}

a, b = Q(7, 16), Q(69, 64)
rng = Random(158)
count = 0
for j in range(5):
    for k in range(1, 21):
        v = {-1: Q(rng.randrange(1, 7))}
        v.update({i: Q(rng.randrange(-5, 6)) for i in range(j, j+k+2)})
        read = projector(v)
        r = {-1: Q(1)}
        adjacent = lambda n: 4*a*b*read({n: Q(1)}, {n+1: Q(1)})
        total = sum(read(trajectory(n,a,b,-1), trajectory(n,a,b,-1)) -
                    read(trajectory(n,a,-b,-1), trajectory(n,a,-b,-1))
                    for n in range(j,j+k))
        cross = 4*b*read(r, {i: Q(1) for i in range(j+1,j+k+1)})
        assert total == adjacent(j+k)-adjacent(j)+cross
        assert cross**2 <= 4*b*b*k
        count += 1
for d in range(1, 15):
    k = d*d
    read = projector({-1: Q(d), **{i: Q(1) for i in range(1, k+1)}})
    cross = 4*b*read({-1: Q(1)}, {i: Q(1) for i in range(1, k+1)})
    assert cross == 2*b*d
    count += 1

for n in range(20):
    def diagonal_score(x):
        return sum((x.get(j,0)+x.get(-j-2,0))**2/2 for j in range(n+3))
    assert diagonal_score(trajectory(n,a,b,-n-3)) - diagonal_score(trajectory(n,a,-b,-n-3)) == 2*b
    count += 1
print(f"{count} exact checks of the static bound and matched co-moving comparator.")
