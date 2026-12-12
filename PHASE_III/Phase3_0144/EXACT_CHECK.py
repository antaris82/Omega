from fractions import Fraction as F
from itertools import product

checks = 0
def check(test):
    global checks
    assert test
    checks += 1

# Finite prefix-set model of the front incidence identities, not a Response kernel test.
words = [w for k in range(7) for w in product(range(4), repeat=k)]
def front(n, w):
    return {v for v in words if len(v) >= len(w)+n and v[:len(w)] == w
            and all(a < 2 for a in v[len(w):len(w)+n])}
for w in [(), (0,), (1,), (0, 1)]:
    for n, m, k in product(range(5), repeat=3):
        v = w + (0,)*k
        check(front(n, w) & front(m, v) == front(max(m,n-k,0), v))
        check(front(n, w) & front(m, w) == front(max(n,m), w))
    for n,m in product(range(5), repeat=2):
        check(not (front(n, w+(0,)) & front(m,w+(1,))))

# Exact bands of the four-ary converter; coefficients derived from nested fronts.
weights = tuple(F(x,24) for x in (1,1,2,4,16))
y = (F(1),)*5
Q = {n: tuple(F(i < 5-n) for i in range(5)) for n in range(1,5)}
def dot(x,y): return sum(a*b*w for a,b,w in zip(x,y,weights))
def mul(x,y): return tuple(a*b for a,b in zip(x,y))
def D(n): return tuple(1-2*v for v in Q[n])
a=mul(mul(D(4),D(3)),D(2)); b=mul(mul(D(3),D(2)),D(1))
def refl(a,x): return tuple(2*dot(a,x)*v-u for v,u in zip(a,x))
r=refl(b,refl(a,y))
check(sum(weights)==1)
check(dot(a,y)==F(3,4)); check(dot(b,y)==F(1,2)); check(dot(a,b)==F(5,12))
check(dot(a,a)==dot(b,b)==1); check(r==tuple(F(x,4) for x in (9,-3,11,-3,-1)))
check(dot(r,r)==1); check(dot(y,r)==0)
check(r==tuple(-F(1,4)-F(1,2)*q1+F(7,2)*q2-F(7,2)*q3+3*q4 for q1,q2,q3,q4 in zip(Q[1],Q[2],Q[3],Q[4])))
for n in range(1,5): check(dot(y,Q[n])==F(1,3*2**(n-1)))

# Fixed-space and no-drive control on the abstract verified two-mode scattering table.
c,d=F(4,5),F(3,5)
check(c*c+d*d==1); check((1-d)/c==F(1,2))
check(c-d*F(1,2)==F(1,2)); check(d+c*F(1,2)==1)
check(F(1,5)*(F(1,4)+1)==F(1,4))
for p,q in product(range(-6,7),repeat=2):
    a,b=F(p,7),F(q,7)
    W=(-d*b+c*a,c*b+d*a)
    check((W==(b,a)) == (b==a/2))
    if b==a/2 and b/2+a==0: check(a==b==0)
    aa,e=c*a-d*b,d*a+c*b
    check(aa*aa+e*e==a*a+b*b)
    if b==0: check(aa==c*a and e==d*a)
for n in range(1,31):
    check(c**(2*n)+sum(d*d*c**(2*k) for k in range(n))==1)
    check(sum(d*d*c**(2*k) for k in range(n))==1-c**(2*n))
print(f'PASS {checks} exact finite prefix-incidence, rational front-band and scattering checks')
