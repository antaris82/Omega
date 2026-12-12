from fractions import Fraction as Q
from itertools import product

g = Q(1,8)*(1-Q(1,8))
s = Q(1,8)
assert g == Q(7,64) and s/(g+s) == Q(8,15)

grid = [Q(0), Q(1,8), Q(1,4), Q(1), Q(8)]
for points in product(grid, repeat=3):
    for s in grid[1:]:
        weights = (Q(1,5), Q(1,3), Q(7,15))
        w = sum(a for a, l in zip(weights, points) if l<=s)
        r = sum(a*s/(l+s) for a,l in zip(weights,points))
        assert w<=2*r<=1+w
        for d in grid:
            for l in points:
                assert 0<=s/(l+s)-s/(l+s+d)<=d/(s+d)
for m,n in product(grid, repeat=2):
    B = lambda s,m: 1-Q(1)/(2+s*m)
    assert B(0,m)==B(0,n)
    assert (B(1,m)==B(1,n))==(m==n)
print("PASS: binary-ternary 8/15, finite spectral bands, normalized scalar resolvent bound, and static comparison.")
