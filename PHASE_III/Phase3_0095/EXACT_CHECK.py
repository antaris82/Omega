"""Independent exact finite-model checks; no Lean execution or universal proof."""
from collections import Counter
from fractions import Fraction as Q
from itertools import product
from math import isqrt
from random import Random

rng = Random(9502)
counts = Counter()


def check(tag, actual, expected):
    if actual != expected:
        raise AssertionError((tag, actual, expected))
    counts[tag] += 1


def words(q, n):
    return list(product(range(q), repeat=n))


def rate(q, u):
    return (q-1)*q**len(u)


def pivot_read(q, a, i, b, j):
    # The zero child is the pivot. Coefficients at every nonpivot child are read directly.
    return Q(int(a == b)*(int(i == j)-int(i == 0)), rate(q, a))


def matmul(a, b):
    return [[sum((x*y for x, y in zip(row, col)), Q(0)) for col in zip(*b)] for row in a]


def trace(a):
    return sum((row[i] for i, row in enumerate(a)), Q(0))


for q in range(2, 5):
    for N in range(1, 4):
        parents = [u for n in range(N) for u in words(q, n)]
        idx = [(u, j) for u in parents for j in range(1, q)]
        diag = [Q(1, rate(q, u)) for u, j in idx]
        mat = [[pivot_read(q, u, i, v, j) for v, j in idx] for u, i in idx]
        for i, row in enumerate(mat):
            for j, entry in enumerate(row):
                check('actual pivot matrix entries', entry, diag[i] if i == j else Q(0))
        check('whole Haar trace', trace(mat), Q(N))
        check('whole Haar inverse-square trace', sum(x*x for x in diag), Q(q, (q-1)**2)*(1-Q(1, q**N)))
        # Dense exact cross-level shears, with explicitly known inverse.
        if N > 1 and len(idx) <= 30:
            d = len(idx)
            for _ in range(5):
                i, j = 0, rng.randrange(q-1, d)
                t = Q(rng.randrange(-7, 8), 3)
                U = [[Q(a == b) for b in range(d)] for a in range(d)]
                V = [row[:] for row in U]
                U[i][j], V[i][j] = t, -t
                check('mixed-level similarity', trace(matmul(matmul(U, mat), V)), trace(mat))
                check('reverse square similarity', trace(matmul(matmul(V, mat), U)), trace(mat))


def scaled_green(q, a, b):
    # Direct recurrence G695, not common-prefix closed form.
    if not a:
        return Q(0)
    return scaled_green(q, a[:-1], b[:-1]) + q*(a == b) - (a[:-1] == b[:-1])


def increment(q, u, a, b):
    if not (a[:len(u)] == b[:len(u)] == u):
        return Q(0)
    n = len(u)+1
    return scaled_green(q, a[:n], b[:n])-scaled_green(q, a[:n-1], b[:n-1])


for q in range(2, 5):
    for L in range(1, 4):
        X = words(q, L)
        mass2 = Q(1, q**(2*L))
        internal = [u for n in range(L) for u in words(q, n)]
        vecs = {u: [increment(q, u, a, b) for a in X for b in X] for u in internal}
        def pair(x, y):
            return mass2*sum((a*b for a, b in zip(x,y)), Q(0))
        for i, u in enumerate(internal):
            check('lifted block norm', pair(vecs[u],vecs[u]), Q(q-1,q**(2*len(u))))
            for v in internal[:i]:
                check('common-level Green orthogonality', pair(vecs[u],vecs[v]), Q(0))
        for _ in range(10):
            cut = [()]
            for _ in range(rng.randrange(len(internal)+1)):
                eligible = [u for u in cut if len(u)<L]
                if not eligible:
                    break
                u = rng.choice(eligible)
                cut.remove(u)
                cut.extend(u+(j,) for j in range(q))
            def cell(a):
                return next(u for u in cut if a[:len(u)] == u)
            # Adaptive kernel is the sum of retained actual increments, not an assumed closed form.
            retained = [u for u in internal if any(v[:len(u)] == u and len(v)>len(u) for v in cut)]
            residual = [scaled_green(q,a,b)-sum((vecs[u][i] for u in retained),Q(0))
                        for i,(a,b) in enumerate(product(X,repeat=2))]
            target = q*(sum((Q(1,q**(2*len(u))) for u in cut),Q(0))-Q(1,q**L))
            check('finite adaptive HS residual scaled',pair(residual,residual),target)
            # Check all leaves have a unique cut ancestor.
            for a in X:
                check('cut coverage',sum(a[:len(u)] == u for u in cut),1)


def M(k,l,z):
    x,p = z
    den=1+k*k*l
    a=(1-k*k*l)/den
    b=2*k/den
    return a*x+b*p,a*p-l*b*x


def iterate(k,l,z,m):
    for _ in range(m):
        z=M(k,l,z)
    return z


def energy(l,z):
    return z[1]**2+l*z[0]**2


def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))


for _ in range(300):
    l=Q(rng.randrange(1,31),rng.randrange(1,7))
    k=Q(rng.randrange(-7,8),rng.randrange(1,12))
    m,j=rng.randrange(1,6),rng.randrange(0,5)
    z=(Q(rng.randrange(-4,5),3),Q(rng.randrange(-4,5),5))
    fine=iterate(k/2**j,l,z,m*2**j)
    coarse=iterate(k,l,z,m)
    bound=Q(4*m*m,9)*k**6*l**3*(1-Q(1,4**j))**2*energy(l,z)
    check('dyadic time bound',energy(l,diff(fine,coarse))<=bound,True)
    check('exact temporal conservation',energy(l,fine),energy(l,z))

for _ in range(120):
    q=rng.randrange(2,5)
    rates=[Q((q-1)*q**n) for n in range(4)]
    states=[(Q(rng.randrange(-5,6),4),Q(rng.randrange(-5,6),3)) for _ in rates]
    N=rng.randrange(1,5); m=rng.randrange(1,4);j=rng.randrange(1,4);k=Q(1,rng.randrange(2,9))
    fine=[iterate(k/2**j,l,z,m*2**j) for l,z in zip(rates,states)]
    coarse=[iterate(k,l,z,m) if n<N else (Q(0),Q(0)) for n,(l,z) in enumerate(zip(rates,states))]
    error=sum(energy(l,diff(x,y)) for l,x,y in zip(rates,fine,coarse))
    tail=sum(energy(l,z) for l,z in zip(rates[N:],states[N:]))
    temporal=sum(energy(l,diff(x,y)) for l,x,y in zip(rates[:N],fine[:N],coarse[:N]))
    budget=tail+Q(4*m*m,9)*k**6*(1-Q(1,4**j))**2*sum(l**3*energy(l,z) for l,z in zip(rates[:N],states[:N]))
    check('space-time orthogonal budget',error,tail+temporal)
    check('space-time bound',error<=budget,True)

for _ in range(300):
    u,v=(Q(rng.randrange(-20,21),rng.randrange(1,12)) for _ in range(2))
    a,b=M(u,Q(1),(Q(1),Q(0)))
    c,d=M(v,Q(1),(Q(1),Q(0)))
    check('closed transported coefficient defect',(a-c)**2+(b-d)**2,4*(u-v)**2/((1+u*u)*(1+v*v)))

for q in range(2,40):
    for n in range(9):
        lam=(q-1)*q**n
        check('rational frequency obstruction',isqrt(lam)**2==lam,n%2==0 and isqrt(q-1)**2==q-1)

# A genuine false rectangular reversal, unlike the former square mutation.
U=[[Q(1)],[Q(0)]]; V=[[Q(1),Q(0)]]; A=[[Q(5),Q(0)],[Q(0),Q(-5)]]
check('rectangular compression counterexample',trace(matmul(matmul(V,A),U))-trace(A),Q(5))
# A missing orientation cannot be detected from the diagonal alone.
check('orientation negative control',M(Q(1),Q(1),(Q(1),Q(0)))==M(Q(-1),Q(1),(Q(1),Q(0))),False)
for name,count in sorted(counts.items()):
    print(f'{name}: {count} PASS')
print('TOTAL:',sum(counts.values()),'PASS (exact finite models; not Lean)')
