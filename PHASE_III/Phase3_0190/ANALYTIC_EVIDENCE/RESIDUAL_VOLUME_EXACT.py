"""Finite rational counting on two native Euclidean energy cells.

The counting prescription is a geometric comparison ensemble, not a sampled
Omega event process. No q-level or probability weight is supplied to the grid.
"""
from collections import Counter
from fractions import Fraction as Q
from itertools import product

def measure_grid(n):
    # Coordinates (2j+1)/(2n), cell side h=1/n. Neither block is zero.
    coord = range(1-2*n,2*n,2)
    block = Counter(a*a+b*b for a,b in product(coord,repeat=2))
    limit = (2*n)**2
    ratios = Counter()
    for u, nu in block.items():
        for v, nv in block.items():
            if u+v <= limit:
                ratios[Q(u,u+v)] += nu*nv
    count = sum(ratios.values())
    assert count>0
    # Count both sides of every jump; between jumps the discrepancy is linear.
    seen=0; worst=Q(0)
    for q, c in sorted(ratios.items()):
        assert 0<q<1 and ratios[1-q]==c
        worst=max(worst,abs(Q(seen,count)-q),abs(Q(seen+c,count)-q))
        seen+=c
    assert seen==count
    h=Q(1,n)
    bound=(16*h+8*h**3)/(1-h)**4
    assert worst<=bound
    for w in [Q(0),Q(1),Q(1,10),Q(9,25),Q(1,2),Q(16,25),Q(9,10)]:
        left=sum(c for q,c in ratios.items() if q<w)
        right=sum(c for q,c in ratios.items() if q>w)
        ties=ratios[w]
        assert left+right+ties==count
        assert abs(Q(left,count)-w)<=worst
        assert abs(Q(left+ties,count)-w)<=worst
    print(f'n={n:2d}, admitted grid points={count:9d}, distinct q={len(ratios):7d}, exact CDF discrepancy={worst} ({float(worst):.8f}), analytic bound={bound}',flush=True)
    return worst

if __name__=='__main__':
    for n in (2,4,8,16,32):
        measure_grid(n)
    print('PASS exact full-jump CDF verification at five resolutions; all counts from quadratic energy ball.')
