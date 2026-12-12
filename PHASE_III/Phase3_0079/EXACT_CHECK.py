from fractions import Fraction as Q
from itertools import product
import random

count = 0

def check(a, b):
    global count
    assert a == b, (a, b)
    count += 1

# Edge address () is the common incoming edge. Other addresses are paths
# from the selected root, with the newest label last (model convention).
def radial(A, depth):
    r = Q(1, len(A))
    d = {(): -r}
    for m in range(1, depth + 1):
        d.update((w, r**m * (1-r)) for w in product(A, repeat=m))
    return d

def pair(x, y):
    return sum((v*y.get(e, 0) for e,v in x.items()), Q(0))

def normal(w, A):
    return {w: Q(-1), **{w+(c,): Q(1) for c in A}}

rng = random.Random(79)
for q in range(2, 6):
    for t in range(2, 6):
        for k in range(min(q,t)+1):
            A = tuple(range(q))
            B = tuple(range(k)) + tuple(range(q, q+t-k))
            r, s = Q(1,q), Q(1,t)
            z = k*r*s
            expected = r*s + (1-r)*(1-s)*z/(1-z)
            check(expected > 0, True)
            for H in range(1,5):
                LA, LB = radial(A,H), radial(B,H)
                check(pair(LA,LB), r*s+(1-r)*(1-s)*sum(z**m for m in range(1,H+1)))
                check(pair(LA,LB)+(1-r)*(1-s)*z**(H+1)/(1-z),expected)
                check(pair(LA,LA)+(1-r)*r**(H+1),r)
                check(pair(LB,LB)+(1-s)*s**(H+1),s)
                R = {e:-v for e,v in LA.items()}
                R[()] -= 1
                for _ in range(5):
                    m = rng.randrange(H)
                    w = tuple(rng.choice(B) for _ in range(m))
                    v = pair(R,normal(w,B))
                    if set(A)<=set(B):
                        check(v,0)
                    if not set(A)&set(B) and m>0:
                        check(v,0)
                if A==B:
                    check(expected,r)
                elif set(A)<=set(B):
                    check(expected,s)
                    d=next(c for c in B if c not in A)
                    check(LA.get((d,),0),0)
                    check(LB[(d,)],s*(1-s))
                elif set(B)<=set(A):
                    check(expected,r)
                if k==0:
                    check(expected,r*s)
                    # Projection of L_B onto the full A-sector, if constructed:
                    # its normal pairings are s times those of C.
                    for w in [()]+[(c,) for c in A] if H>=2 else [()]:
                        check(pair(LB,normal(w,A)),s if not w else 0)

# Independent finite Gram projection, not a proof of infinite operator existence.
def solve(G,b):
    a=[list(map(Q,row))+[Q(rhs)] for row,rhs in zip(G,b)]
    n=len(a)
    for j in range(n):
        i=next(i for i in range(j,n) if a[i][j])
        a[i],a[j]=a[j],a[i]
        v=a[j][j]; a[j]=[x/v for x in a[j]]
        for i in range(n):
            if i!=j:
                v=a[i][j]; a[i]=[x-v*y for x,y in zip(a[i],a[j])]
    return [row[-1] for row in a]

def project(x,A,H):
    N=[normal(w,A) for m in range(H+1) for w in product(A,repeat=m)]
    coeff=solve([[pair(u,v) for v in N] for u in N],[pair(x,u) for u in N])
    Y={e:sum((c*v.get(e,0) for c,v in zip(coeff,N)),Q(0)) for e in set().union(*(v.keys() for v in N))}
    for v in N:
        check(pair(Y,v),pair(x,v))
    return {e:v for e,v in Y.items() if v}

for A,B in [((0,1),(2,3)),((0,1),(1,2)),((0,1),(0,1,2)),((0,1,2),(1,2,3))]:
    for H in (0,1,2):
        C={():Q(-1)}
        LA,LB=project(C,A,H),project(C,B,H)
        AB,BA=project(LB,A,H),project(LA,B,H)
        check(AB!=BA,True)
        check(pair(LA,LA)>0,True)
        check(pair(LB,LB)>0,True)
print(f'PASS {count} exact rational model assertions; no kernel or total sector projector claim')
