from fractions import Fraction as F
from itertools import product

count = 0

def check(p):
    global count
    assert p
    count += 1

def code(H, amplitude):
    return {w: (amplitude(n) if w[0] == 0 else -amplitude(n))
            for n in range(H) for w in product(range(2), repeat=n+1)}

def pairing(p, r, power=0):
    return sum((F(2)**(-len(w)) * F(2)**(power*(len(w)-1)) * a * r.get(w, 0)
                for w, a in p.items()), F(0))

def project(p,H):
    return {w:a for w,a in p.items() if len(w)<=H}

def diff(p,r):
    return {w:p.get(w,0)-r.get(w,0) for w in p.keys()|r.keys()}

def D(p):
    return {w:F(2)**(len(w)-1)*a for w,a in p.items()}

def R(p):
    return {w:a/(1+F(2)**(len(w)-1)) for w,a in p.items()}

def form(p,r):
    return pairing(p,r)+pairing(p,r,1)

a=lambda n: F(2)**(-n)
stages=[code(H,a) for H in range(11)]
for H,p in enumerate(stages):
    for n in range(H):
        for u in product(range(2),repeat=n):
            check(p[(0,)+u]+p[(1,)+u]==0)
    check(pairing(p,p)==sum((a(n)**2 for n in range(H)),F(0)))
    check(form(p,p)==sum((a(n)**2+a(n) for n in range(H)),F(0)))
    check(pairing(D(p),D(p))==H)
    check(D(p)==code(H,lambda _:F(1)))
    for i in range(H+1):
        old=stages[i]
        check(project(p,i)==old)
        tail=diff(p,old)
        check(pairing(old,p)==pairing(old,old))
        check(form(old,p)==form(old,old))
        check(pairing(tail,tail)==sum((a(n)**2 for n in range(i,H)),F(0)))
        check(form(tail,tail)==sum((a(n)**2+a(n) for n in range(i,H)),F(0)))
        check(form(tail,tail)<=4*(a(i)-a(H)))
        check(form(tail,tail)<=4*a(i))
        check(pairing(D(old),D(old))<=pairing(D(p),D(p)))
        check(project(D(p),i)==D(old))
# Explicit dyadic tail modulus, also test arbitrarily deep closed-form stage identities.
for k in range(80):
    N=2*k+2
    check(4*a(N)==a(k)**2)
    for m in (0,1,3,10,50):
        H=N+m
        check(sum((a(n)**2+a(n) for n in range(N,H)),F(0))<=a(k)**2)
for H in range(1,81):
    b=sum((a(n)**2 for n in range(H)),F(0))
    e=sum((a(n) for n in range(H)),F(0))
    check(b==F(4,3)*(1-F(4)**(-H)))
    check(e==2*(1-a(H)))
    check(b+e<F(10,3))
# Independent finite-model checks of the resolvent shift and adjoint test identity.
for H in range(1,7):
    for j in range(1,10):
        p=code(H,lambda n:F((n+1)*j, j+n+2))
        r=code(H,lambda n:F((-1)**n*(n+2),j+n+3))
        d=D(p)
        check(pairing(d,r)==pairing(p,D(r)))
        check(form(p,r)==pairing(p,r)+pairing(d,r))
        x=R(p)
        t={w:x[w]+D(x)[w] for w in x}
        check(t==p)
        check(pairing(D(x),r)==pairing(x,D(r)))
print(f'PASS R139 exact finite model: {count} assertions; binary levels, cutoff coherence, dyadic form tails, growing operator norms, finite adjoint identities.')
print('No infinite quantifier or Lean kernel is tested by this model.')
