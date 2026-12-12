from fractions import Fraction as F

c, d = F(4,5), F(3,5)
checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

def add(*terms):
    out = {}
    for a, xs in terms:
        for i,v in xs.items():
            out[i] = out.get(i,0) + a*v
    return {i:v for i,v in out.items() if v}

def step(xs, back=False):
    terms = []
    for i, a in xs.items():
        if not back:
            col = {0:c,1:d} if i == 0 else {0:-d,1:c} if i == -1 else {i+1:1}
        else:
            col = {0:c,-1:-d} if i == 0 else {0:d,-1:c} if i == 1 else {i-1:1}
        terms.append((a,col))
    return add(*terms)

def spin(xs, n):
    for _ in range(abs(n)):
        xs = step(xs,n < 0)
    return xs

def inner(x,y):
    return sum(a*y.get(i,0) for i,a in x.items())

def out(x):
    return {i:a for i,a in x.items() if i>0}

def first(x):
    return x.get(1,0)

core = {0:F(1)}
fake = {-1:F(3,4),-2:F(2,4),-3:F(1,4),-4:F(1,4),-5:F(1,4)}
check(inner(fake,fake) == 1 and inner(fake,core) == 0)
check(out(fake) == out(core) == {})
check(out(step(fake)) == out(step(core)) == {1:d})
check(spin(step(fake),-1) == fake)
for n in range(1,25):
    live = spin(core,n)
    v = out(live)
    p = 1-c**(2*n)
    check(inner(v,v) == p)
    z = add((c**n,core),(-1,spin(core,-n)))
    check(inner(z,z) == p and inner(core,z) == 0)
    check(out(spin(z,n)) == add((c**n,v)))
    check(inner(v,out(spin(z,n)))**2 / p**2 == c**(2*n))
    for m in range(12):
        z_m = spin(z,-m)
        check(all(i < 0 for i in z_m))
        check(all(not out(spin(z_m,j)) for j in range(m+1)))
        check(inner(spin(core,-(n+m)),z_m)**2 == p**2)
        for h in range(5):
            latent = spin(z_m,n+m+h)
            actual = spin(core,h)
            check(inner(latent,actual)**2 / p == p)
    # Copy the newly arriving cohort at precisely n, without copying prior cohorts.
    a = d*c**(n-2)
    copy = { -n:a }
    check(0 <= a*a <= 1)
    check(first(spin(copy,n)) == first(live))
    check(all(first(spin(copy,j)) == 0 for j in range(n)))
check((d+c)**2/2 == F(49,50))
check((d-c)**2/2 == F(1,50))
check(d*c == F(12,25))
print(f'PASS: {checks} exact rational checks')
