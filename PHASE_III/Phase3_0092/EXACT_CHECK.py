from fractions import Fraction as Q
from collections import Counter
from itertools import product
from random import Random

checks = Counter()

def check(a, b, label):
    assert a == b, (label, a, b)
    checks[label] += 1

def solve(A, b):
    K = [list(map(Q, row)) + [Q(v)] for row, v in zip(A, b)]
    for i in range(len(K)):
        k = next(k for k in range(i, len(K)) if K[k][i])
        K[i], K[k] = K[k], K[i]
        v = K[i][i]
        K[i] = [x/v for x in K[i]]
        for k in range(len(K)):
            if k != i:
                v = K[k][i]
                K[k] = [x-v*y for x,y in zip(K[k],K[i])]
    return [row[-1] for row in K]

def net(n, edges, R, I):
    assert sum(I) == 0
    L = [[Q(0) for _ in range(n)] for _ in range(n)]
    for (a,b),r in zip(edges,R):
        L[a][a]+=1/r; L[b][b]+=1/r
        L[a][b]-=1/r; L[b][a]-=1/r
    V = solve([row[1:] for row in L[1:]],I[1:])
    V = [Q(0)] + V
    flows = [(V[a]-V[b])/r for (a,b),r in zip(edges,R)]
    return V, flows

def dot(a,b):
    return sum(x*y for x,y in zip(a,b))

rng = Random(3092)
for n in range(2,10):
    for i in range(20):
        E = [(rng.randrange(k),k) for k in range(1,n)]
        if i%2:
            E += [(a,b) for a,b in product(range(n),repeat=2) if a<b and (a,b) not in E and rng.randrange(3)==0]
        R = [Q(rng.randrange(1,8),rng.randrange(1,6)) for _ in E]
        S = [Q(rng.randrange(1,8),rng.randrange(1,6)) for _ in E]
        f = [Q(rng.randrange(-4,5),rng.randrange(1,4)) for _ in range(n-1)]; f = [-sum(f)]+f
        g = [Q(rng.randrange(-4,5),rng.randrange(1,4)) for _ in range(n-1)]; g = [-sum(g)]+g
        vf, ir = net(n,E,R,f)
        vs, isf = net(n,E,S,f)
        vg, js = net(n,E,S,g)
        check(dot(g,[a-b for a,b in zip(vs,vf)]),sum((s-r)*a*b for r,s,a,b in zip(R,S,ir,js)), 'mixed Neumann response')
        check(dot(f,vg),dot(g,vs),'reciprocity')
        check(dot(f,vf),sum(r*a*a for r,a in zip(R,ir)), 'network energy')

def step(k,l,z):
    x,p = z
    return tuple(solve([[1,-k],[k*l,1]],[x+k*p,p-k*l*x]))

def energy(l,z):
    x,p = z
    return p*p+l*x*x

def diff(a,b):
    return tuple(x-y for x,y in zip(a,b))

for l,k,t in product((Q(1,3),Q(1),Q(5),Q(256),Q(65536)), (Q(0),Q(1,17),Q(1,2),Q(2),Q(-1,4)), (Q(0),Q(1,11),Q(2),Q(-3,4))):
    for z in [(Q(1),Q(0)),(Q(0),Q(1)),(Q(3,5),Q(-2,7))]:
        u,v = step(k,l,z),step(t,l,z)
        d = (1+k*k*l)*(1+t*t*l)
        check(energy(l,diff(u,v)),4*l*(k-t)**2/d*energy(l,z),'two-step parameter error')
        s=k*k*l
        half=step(k/2,l,step(k/2,l,z))
        beta=4*s**3/((1+s)*(4+s)**2)
        check(energy(l,diff(u,half)),beta*energy(l,z),'step doubling error')
        check(0<=beta<4,True,'step doubling stability bound')
        check(beta<=s**3/4,True,'step doubling low-rate bound')
        Z,U=z,z
        for m in range(1,5):
            Z=step(k,l,Z); U=step(k/2,l,step(k/2,l,U))
            check(energy(l,diff(Z,U))<=min(4,m*m*beta)*energy(l,z),True,'accumulated error')

# On a finite cylinder partition, compute detail energies directly from cell averages.
for q,N in product(range(2,5),range(1,5)):
    words=list(product(range(q),repeat=N))
    f={w:Q(rng.randrange(-7,8),rng.randrange(1,6)) for w in words}
    averages={}
    for d in range(N+1):
        for v in product(range(q),repeat=d):
            averages[v]=sum(f[w] for w in words if w[:d]==v)/q**(N-d)
    D={}
    for d in range(N):
        for v in product(range(q),repeat=d):
            D[v]=sum((averages[v+(a,)]-averages[v])**2 for a in range(q))/q**(d+1)
    E=sum((q-1)*q**len(v)*e for v,e in D.items())
    for cut in range(N+1):
        direct=sum((f[w]-averages[w[:cut]])**2 for w in words)/q**N
        tail=sum(e for v,e in D.items() if len(v)>=cut)
        check(direct,tail,'actual cylinder Parseval tail')
        check((q-1)*q**cut*tail<=E,True,'actual cylinder spectral bound')
    F=[()]
    for _ in range(2*N):
        candidates=[v for v in F if len(v)<N]
        if not candidates: break
        u=rng.choice(candidates)
        F=sorted([v for v in F if v!=u]+[u+(a,) for a in range(q)])
        omitted=[v for v in D if any(v[:len(w)]==w for w in F)]
        residual=sum((f[w]-averages[next(v for v in F if w[:len(v)]==v)])**2 for w in words)/q**N
        check(residual,sum(D[v] for v in omitted),'adaptive Parseval tail')
        check(sum(Q(1,q**len(v)) for v in F),Q(1),'adaptive mass')
        check((q-1)*q**min(map(len,F))*residual<=E,True,'adaptive sharp rate bound')

# A bounded energy-preserving map need not converge in operator norm.
for n in range(2,20):
    k=Q(1,2**n); l=Q(2**(4*n)); s=k*k*l
    beta=4*s**3/((1+s)*(4+s)**2)
    check(beta>Q(1),True,'high-rate obstruction')

print(f'{sum(checks.values())} exact rational checks: {dict(checks)}')
