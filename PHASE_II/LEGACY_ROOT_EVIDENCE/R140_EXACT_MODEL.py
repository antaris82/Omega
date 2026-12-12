from fractions import Fraction as F
from itertools import product
from random import Random

count = 0
rng = Random(140)

def check(x):
    global count
    assert x
    count += 1

def words(q, H):
    return [w for d in range(H + 1) for w in product(range(q), repeat=d)]

def proj(q, W, a):
    return {w: a[w] if not w else a[w] - sum(a[(c,) + w[1:]] for c in range(q)) / q for w in W}

def rate(q, w):
    return (q - 1) * q ** (len(w)-1) if w else 0

def pair(q, W, a, b, form=False):
    return sum(F(1,q**len(w)) * (1 + rate(q,w) if form else 1) * a[w] * b[w] for w in W)

def sub(W,a,b):
    return {w: a[w]-b[w] for w in W}

for q in range(1,6):
    for H in range(5):
        W = words(q,H)
        for trial in range(12):
            a = {w:F(rng.randrange(-9,10),rng.randrange(1,8)) if rng.randrange(3)==0 else F(0) for w in W}
            b = {w:F(rng.randrange(-7,8),rng.randrange(1,6)) if rng.randrange(2)==0 else F(0) for w in W}
            pa,pb = proj(q,W,a),proj(q,W,b)
            ra = sub(W,a,pa)
            check(pa[()] == a[()])
            check(proj(q,W,pa) == pa)
            check(proj(q,W,sub(W,a,b)) == sub(W,pa,pb))
            for u in W:
                if len(u)<H:
                    check(sum(pa[(c,)+u] for c in range(q)) == 0)
            for form in (False,True):
                check(pair(q,W,pa,b,form)==pair(q,W,a,pb,form))
                check(pair(q,W,ra,pb,form)==0)
                check(pair(q,W,a,a,form)==pair(q,W,pa,pa,form)+pair(q,W,ra,ra,form))
                check(pair(q,W,pa,pa,form)<=pair(q,W,a,a,form))
                dp,da=sub(W,pa,pb),sub(W,a,b)
                check(pair(q,W,dp,dp,form)<=pair(q,W,da,da,form))
            for s in (lambda w:F(1,1+rate(q,w)),lambda w:F(rate(q,w)),lambda w:F(int(len(w)<=H//2))):
                scaled={w:s(w)*a[w] for w in W}
                check(proj(q,W,scaled)=={w:s(w)*pa[w] for w in W})

# A nonzero sibling coefficient can create additional support after projection.
W=words(2,1); a={():F(3),(0,):F(1),(1,):F(0)}
p=proj(2,W,a)
check(p=={():F(3),(0,):F(1,2),(1,):F(-1,2)})
check(sum(p[w] for w in W if w)==0)
# q=1: all positive-depth differences vanish, constant root retained.
W=words(1,4); a={w:F(len(w)+1) for w in W}; p=proj(1,W,a)
check(p[()]==1 and all(p[w]==0 for w in W if w))
print(f'PASS R140 projection model: {count} exact finite rational assertions; not Lean/kernel validation.')
