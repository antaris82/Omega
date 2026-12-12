"""Finite rational comparison checks; not a kernel proof or an intrinsic dynamics selection."""
from fractions import Fraction as Q
from itertools import product

checks = 0

def check(p):
    global checks
    assert p
    checks += 1

# Actual overlap coefficients from the fixed-f Response construction.
for f in range(3, 101):
    C = Q(f - 2, 4 * (f - 1))
    dark = 1 - 4 * C
    check(dark == Q(1, f - 1))
    total = Q(16, 3) * C * dark
    for N in range(0, 25):
        # h_0=-1, h_j=2^-j for j>0. The sign of h_0 does not affect energy.
        retained = 4*C*dark*sum((Q(1, 4**j) for j in range(N+1)), Q(0))
        tail = 4*C*dark*Q(1, 3*4**N)
        check(retained + tail == total)
        check(0 <= total <= Q(1, 3))
check(Q(16, 3)*Q(1,8)*Q(1,2)==Q(1,3))

# Four deterministic codewords; two independently recoverable direction labels.
for a,b in product(range(2),repeat=2):
    x=[Q(0)]*4; x[a]=Q(3,5); x[2+b]=Q(4,5)
    check(sum(v*v for v in x)==1)
    check(sum(v*v for v in x[:2])==Q(9,25))
    check(sum(v*v for v in x[2:])==Q(16,25))
    check(x[a]!=0 and x[1-a]==0 and x[2+b]!=0 and x[3-b]==0)

# Rational alternative to the Hadamard mixture: equal density matrices, unequal nonlinear read.
q=Q(3,5);r=Q(4,5)
a=(Q(1),Q(0));b=(Q(0),Q(1));u=(q,r);v=(-r,q)
for i,j in product(range(2),repeat=2):
    check((a[i]*a[j]+b[i]*b[j])/2==(u[i]*u[j]+v[i]*v[j])/2)
J=lambda x:x[0]**2*x[1]**2
check((J(a)+J(b))/2==0)
check((J(u)+J(v))/2==Q(144,625))

# A finite packet in an exact bilateral index model, not a periodic finite shift.
# P is the nonnegative half-line; D is the incoming line at -1.
for shift in range(-15,16):
    for coeff in range(1,11):
        x={k+shift:Q((k*k+coeff)%7-3,7) for k in range(-8,9)}
        read=lambda n:sum((v*v for k,v in x.items() if k+n>=0),Q(0))
        for n in range(0,25):
            check(read(n+1)-read(n)==x.get(-n-1,Q(0))**2)
            check(read(n)==read(0)+sum((x.get(-k-1,Q(0))**2 for k in range(n)),Q(0)))
            check(read(n)<=sum(v*v for v in x.values()))

# Exact rational finite pulse weights from Dot's actual cross overlaps.
q0,q1=Q(1,8),Q(1,32);lam=q0+q1
check(1-lam==Q(27,32))
check(4*(1-lam)*q0==Q(27,64))
check(4*(1-lam)*q1==Q(27,256))
check(4*(1-lam)*lam==Q(135,256))
print(f'PASS {checks} exact rational checks; finite comparison scope only')
