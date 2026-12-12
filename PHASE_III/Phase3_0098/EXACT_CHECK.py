from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter

rng = Random(3098)
counts = Counter()
def check(group, condition):
    assert condition, group
    counts[group] += 1

def wave(k, r, z):
    x, p = z
    s = k*k*r
    a, b = (1-s)/(1+s), 2*k/(1+s)
    return a*x+b*p, a*p-r*b*x

def action(k,r,x,y):
    return (y-x)**2-k*k*r*(x+y)**2

def variation(k,r,x,y,e,f):
    return 2*((y-x)*(f-e)-k*k*r*(x+y)*(e+f))

def rat():
    return Q(rng.randint(-9,9), rng.randint(1,8))

for _ in range(300):
    k,r,x,p,e,f = rat(),abs(rat()),rat(),rat(),rat(),rat()
    y,v=wave(k,r,(x,p)); z,w=wave(k,r,(y,v)); s=k*k*r
    check('action endpoints',y-x+s*(x+y)==2*k*p and y-x-s*(x+y)==2*k*v)
    check('action expansion',action(k,r,x+e,y+f)==action(k,r,x,y)+variation(k,r,x,y,e,f)+action(k,r,e,f))
    check('action boundary',variation(k,r,x,y,e,f)==4*k*(v*f-p*e))
    check('two-step stationarity',variation(k,r,x,y,0,e)+variation(k,r,y,z,e,0)==0)
    check('two-step exact second variation',action(k,r,x,y+e)+action(k,r,y+e,z)-action(k,r,x,y)-action(k,r,y,z)==2*(1-s)*e*e)

# Balanced word coefficients on actual depth convention: root at depth 0,
# rate of a nonempty word at depth d is (q-1)*q**(d-1).
def rate(q,w): return Q((q-1)*q**(len(w)-1)) if w else Q(0)
def state(q,N):
    out={(): (rat(),rat())}
    for d in range(1,N+1):
        for parent in product(range(q),repeat=d-1):
            v=[(rat(),rat()) for _ in range(q-1)]
            v.append((-sum(x for x,p in v),-sum(p for x,p in v)))
            out.update({(c,)+parent:z for c,z in enumerate(v)})
    return out

def evolve(q,k,m,Z):
    out=dict(Z)
    for _ in range(m):
        out={w:wave(k,rate(q,w),z) if w else z for w,z in out.items()}
    return out

def energies(q,Z):
    out={}
    for w,(x,p) in Z.items():
        d=len(w);out[d]=out.get(d,Q(0))+Q(1,q**d)*(p*p+rate(q,w)*x*x)
    return out

def product_forms(q,Z):
    Wp=sum(Q(1,q**len(w))*p*p for w,(x,p) in Z.items())
    Wx=sum(Q(1,q**len(w))*x*x for w,(x,p) in Z.items())
    A=sum(Q(1,q**len(w))*rate(q,w)*x*x for w,(x,p) in Z.items())
    return Wp+A+Z[()][0]**2,Wp+Wx+A

for q in range(2,6):
    for _ in range(24):
        N=rng.randint(1,3);Z=state(q,N);k=rat();m=rng.randint(0,5)
        V=evolve(q,k,m,Z);e=energies(q,Z);f=energies(q,V);total=sum(e.values())
        check('depth energy invariance',e==f)
        if total:
            pi={d:x/total for d,x in e.items()};rho={d:x/sum(f.values()) for d,x in f.items()}
            check('normalized depth shares',pi==rho and sum(pi.values())==1 and min(pi.values())>=0)
            check('quadratic spectral entropy invariance',1-sum(x*x for x in pi.values())==1-sum(x*x for x in rho.values()))
        keep={d for d in range(N+1) if rng.randrange(2)}
        W=state(q,N);W={w:Z[w] if len(w) in keep else W[w] for w in W}
        U=evolve(q,k,m,W)
        check('observation fiber factorization',all(V[w]==U[w] for w in V if len(w) in keep))
        a,b=product_forms(q,Z)
        check('actual product bounds',a<=b<=2*a)
        diff={w:(Z[w][0]-W[w][0],Z[w][1]-W[w][1]) for w in Z}
        outdiff={w:(V[w][0]-U[w][0],V[w][1]-U[w][1]) for w in Z}
        aa,bb=product_forms(q,diff);aaa,bbb=product_forms(q,outdiff)
        check('augmented distance and product bound',aa==aaa and bbb<=2*bb)

# Adaptive full prefix cuts; use actual scaled Green sibling block q delta - 1.
for q in range(2,7):
    for _ in range(20):
        leaves={()}; gain=Q(0)
        for _ in range(rng.randint(1,12)):
            u=rng.choice(sorted(leaves));m=Q(1,q**len(u));leaves.remove(u)
            leaves.update((c,)+u for c in range(q))
            block=sum((m/q)**2*(q*int(i==j)-1)**2 for i in range(q) for j in range(q))
            before=gain;gain+=block
            collision=sum(Q(1,q**(2*len(w))) for w in leaves)
            check('adaptive collision balance',gain==q*(1-collision))
            check('adaptive mass and monotonicity',sum(Q(1,q**len(w)) for w in leaves)==1 and gain>=before)
            check('local entropy gain',block/q==m*m*(1-Q(1,q)))

# Existing G251 coordinate model, not an identification with global response.
def P(z): return z[0],Q(0)
def D(z): return ((z[0]+z[1])/2,)*2
def E(z): return sum(x*x for x in z)
def sub(x,y): return tuple(a-b for a,b in zip(x,y))
for _ in range(100):
    z=(rat(),rat());v=P(D(z))
    check('two-context exact loss',E(z)==E(v)+E(sub(z,D(z)))+E(sub(D(z),v)))
    a=P(z);b=P(D(a));check('two-context cycle factor',E(b)==E(a)/4)

def lin_entropy(z):
    e=E(z);return 1-sum((x*x/e)**2 for x in z)
z=(Q(1),Q(0));v=D(z);w=P(v)
check('entropy not monotone in projection time',lin_entropy(z)==lin_entropy(w)==0 and lin_entropy(v)==Q(1,2) and E(z)>E(v)>E(w))
check('stationarity not minimum',action(Q(2),Q(1),0,1)+action(Q(2),Q(1),1,0)<0)
check('unary ambient form obstruction',product_forms(1,{():(Q(0),Q(0)),(0,):(Q(1),Q(0))})==(0,1))
check('zero-energy state not normalizable',sum(energies(2,{():(Q(1),Q(0))}).values())==0)
check('frozen root differs from free particle',wave(Q(1),Q(0),(Q(0),Q(1)))!=(Q(0),Q(1)))
for name,n in counts.items(): print(f'{name}: {n} PASS')
print(f'TOTAL: {sum(counts.values())} PASS')
