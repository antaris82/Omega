from fractions import Fraction as F

checks = 0
def check(value):
    global checks
    assert value
    checks += 1

def dot(x, y, w=None):
    if w is None:
        return sum(a*b for a,b in zip(x,y))
    return sum(a*b*k for a,b,k in zip(x,y,w))

# Model of the five nested front bands; the actual carrier reduction is in Dot's report.
w = tuple(F(i,24) for i in (1,1,2,4,16))
y = (1,)*5

def D(n):
    return tuple(-1 if i <= 4-n else 1 for i in range(5))
def mul(x,y):
    return tuple(a*b for a,b in zip(x,y))
def refl(v,x):
    return tuple(2*dot(v,x,w)*a-b for a,b in zip(v,x))
a=mul(mul(D(4),D(3)),D(2)); b=mul(mul(D(3),D(2)),D(1))
check(sum(w)==1)
check(dot(a,y,w)==F(3,4)); check(dot(b,y,w)==F(1,2)); check(dot(a,b,w)==F(5,12))
r=refl(b,refl(a,y))
check(r==tuple(F(i,4) for i in (9,-3,11,-3,-1)))
check(dot(r,y,w)==0); check(dot(r,r,w)==1)
# Check exact orthogonality and energy preservation of the reflection product on the band model.
for i in range(5):
    for j in range(5):
        e=tuple(int(k==i) for k in range(5)); f=tuple(int(k==j) for k in range(5))
        check(dot(refl(b,refl(a,e)),refl(b,refl(a,f)),w)==dot(e,f,w))
check(14+3+18+3+28==66); check(66+5==71)
# Arrival frame on the actual scattering bank once its analytic carrier hypotheses hold.
c=F(4,5); d=F(3,5); N=48
check(c*c+d*d==1)
# Coordinates are core followed by incoming i_0,...,i_(N-1).
G=[]
for n in range(1,N+1):
    g=(d*c**(n-1),)+tuple(-d*d*c**(n-2-k) if k<n-1 else c if k==n-1 else F(0) for k in range(N))
    G.append(g)
for i,g in enumerate(G):
    for j,h in enumerate(G):
        check(dot(g,h)==int(i==j))
    check(g[0]**2==d*d*c**(2*i))
    check(sum(v[0]**2 for v in G[:i+1])==1-c**(2*(i+1)))
    for k in range(N):
        # coefficients of z^k (c-z)/(1-cz), and zero before arrival
        expected=0 if i<k else c if i==k else -d*d*c**(i-k-1)
        check(g[k+1]==expected)
# Exact conservation of driven steps, and no-drive recurrence.
for a0 in range(-4,5):
    for b0 in range(-4,5):
        a0=F(a0,7); b0=F(b0,11)
        check((c*a0-d*b0)**2+(d*a0+c*b0)**2==a0*a0+b0*b0)
# Purely rational counterexample: only the outgoing subspace is invariant.
# Coordinates core, outgoing, outside. L interchanges core and outside, fixes outgoing.
L=lambda x:(x[2],x[1],x[0]); K=lambda x:(x[0],0,0)
e=(1,0,0); check(K(L(L(e)))==e); check(K(L(K(L(e))))==(0,0,0))
print('PASS', checks, 'exact rational model assertions; no kernel or global-carrier proof claimed')
