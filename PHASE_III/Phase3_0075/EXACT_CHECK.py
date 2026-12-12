from fractions import Fraction as Q
from itertools import product
import random

count = 0

def check(a, b):
    global count
    assert a == b, (a, b)
    count += 1

# Actual finite coefficient identities for omission marks.
for q in range(1, 21):
    marks = [(-1,) + tuple(int(i != d) for i in range(q+1)) for d in range(q+1)]
    for c in range(q+1):
        check(tuple(sum(row[i] for row in marks)-q*marks[c][i] for i in range(q+2)),
              (-1,) + tuple(q*int(i == c) for i in range(q+1)))
    for n in range(1, 21):
        coeff = [Q(0)]*(n+1)
        for j in range(n):
            coeff[j] += Q(1,q**j)
            coeff[j+1] -= Q(1,q**(j+1))
        check(coeff,[Q(1)]+[Q(0)]*(n-1)+[-Q(1,q**n)])
        check(sum(x*x for x in coeff[1:]),Q(1,q**(2*n)))
for m in range(1, 41):
    check(sum(Q(1,m)**2 for _ in range(m)),Q(1,m))

# Explicit finite radial edge coordinates, independently from closed capacity formulas.
def radial(q,H,depth):
    r=Q(1,q)
    def p(n): return r**(n+1) if n<=H else Q(0)
    return [p(0)] + [p(n-1)-p(n) for n in range(1,depth+1) for _ in range(q**n)]

def energy(a): return sum(t*t for t in a)
for q in range(2,6):
    r=Q(1,q)
    for h in range(5):
        for k in range(5):
            dep=max(h,k)+1
            u,v=radial(q,h,dep),radial(q,k,dep)
            e=[Q(1)]+[Q(0)]*(len(u)-1)
            a=[x-y for x,y in zip(e,u)]
            b=[x-y for x,y in zip(e,v)]
            d=[x-y for x,y in zip(u,v)]
            mid=[(x+y)/2 for x,y in zip(a,b)]
            check(energy(a),1-r+r**(h+2))
            check(energy(b),1-r+r**(k+2))
            check(energy(d),0 if h==k else r**(h+2)+r**(k+2))
            check(energy(d),2*energy(a)+2*energy(b)-4*energy(mid))
            check(energy(mid)>=1-r,True)
            check(energy(d)<=2*(r**(h+2)+r**(k+2)),True)
            check(energy(d)<=Q(1,2**min(h,k)),True)
# Harmonic counterexample: opposite sibling branches with equal splitting.
for q in range(2,10):
    for depth in range(1,11):
        for sign in (-1,1):
            x=Q(sign,q**(depth-1));check(q*(x/q),x)
        check(sum(2*Q(1,q**j) for j in range(depth)),2*Q(q,q-1)*(1-Q(1,q**depth)))
# Scalar parallelogram independent randomized rational inputs.
rng=random.Random(7501)
for _ in range(400):
    a,b=(Q(rng.randint(-100,100),rng.randint(1,30)) for _ in range(2))
    check((a-b)**2+(a+b)**2,2*a*a+2*b*b)
print(f'PASS {count} exact rational assertions; finite model checks, not kernel proofs')
