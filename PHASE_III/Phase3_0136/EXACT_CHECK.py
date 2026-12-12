"""Exact scalar and finite-word counterchecks; not kernel, infinite Hilbert, or KMS proofs."""
from fractions import Fraction as F
from itertools import product

# Direct finite word transfer (prefix cancellation); compare with independent moment formula.
def transfer(mu, nu):
    if mu and nu:
        return (mu[1:], nu[1:]) if mu[0] == nu[0] else None
    if mu: return (mu[1:] + mu[:1], ())
    if nu: return ((), nu[1:] + nu[:1])
    return ((), ())

def apply(q, mu, nu, n):
    weight = F(1)
    for _ in range(n):
        if not (mu or nu): break
        t = transfer(mu, nu)
        if t is None: return F(0), (), ()
        weight /= q
        mu, nu = t
    return weight, mu, nu

count = 0
for q in range(2, 5):
    words = [w for k in range(4) for w in product(range(q), repeat=k)]
    for mu, nu in product(words, repeat=2):
        n = max(len(mu),len(nu)) + 3
        w, a, b = apply(q, mu, nu, n)
        if mu == nu: assert (w, a, b) == (F(1,q**len(mu)),(),())
        elif len(mu) == len(nu): assert w == 0
        else: assert w == 0 or (w == F(1,q**n) and bool(a) != bool(b))
        count += 1
print('PASS finite word transfer checks:', count)

# Finite Wold scalar truncation: overlap and exact remainder of norm series.
count = 0
for q in range(2, 17):
    r=F(1,q); pstar=(1-r)/(1+r)
    for n in range(0, 20):
        weights=[(1-r)*r**k for k in range(n+1)]
        assert sum(weights)==1-r**(n+1)
        # t=pi: alternate signs, and independent closed geometric form.
        s=sum((-1)**k*w for k,w in enumerate(weights))
        assert s==(1-r)*(1-(-r)**(n+1))/(1+r)
        assert sum(w*w for w in weights)==pstar*(1-r**(2*(n+1)))
        count += 1
print('PASS exact finite geometric overlap and tail checks:', count)
count=0
for q in range(2,17):
    r=F(1,q); pstar=(1-r)/(1+r)
    for p0 in (F(0),F(1,7),F(9,25),F(1,2),F(1)):
        p=p0
        for n in range(21):
            assert p==pstar+r**(2*n)*(p0-pstar)
            assert 0<=p<=1
            assert abs(p-pstar)<=r**(2*n)
            p=r*r*p+(1-r)**2
            count+=1
print('PASS affine recurrence and modulus checks:',count)

# Independent finite sum of real coefficients: transpose/adjoint and distinct label ranges.
# Parent index p and child label c; the finite test retains only one step, not a Cuntz representation.
count=0
for q in range(2,7):
    for x in product(range(-1,2),repeat=3):
        y=tuple(F((i*3+c)%5-2,7) for i in range(3) for c in range(q))
        for c in range(q):
            sx=tuple(F(x[i]) if j==c else F(0) for i in range(3) for j in range(q))
            back=tuple(y[i*q+c] for i in range(3))
            assert sum(a*b for a,b in zip(sx,y))==sum(a*b for a,b in zip(x,back))
            assert sum(a*a for a in sx)==sum(a*a for a in x)
            for d in range(q):
                if d!=c:
                    sy=tuple(F(x[i]) if j==d else F(0) for i in range(3) for j in range(q))
                    assert sum(a*b for a,b in zip(sx,sy))==0
            count+=1
print('PASS finite labelled isometry/adjoint checks:',count)
print('LIMIT: finite algebraic identities and word counts only; no infinite norm, strong limit, KMS or Lean validation.')
