from fractions import Fraction as Q
from itertools import product
from random import Random

checks = dict.fromkeys(('Schur/current','Green','Haar','traces','error transfer'), 0)

def eq(a,b,k):
    assert a==b, (k,a,b)
    checks[k]+=1

def tree(rng, n):
    V={()}
    leaves={()}
    for _ in range(n):
        v=rng.choice(sorted(leaves))
        kids={v+(i,) for i in range(rng.randrange(2,5))}
        leaves.remove(v); leaves |= kids; V |= kids
    return sorted(V,key=lambda v:(len(v),v)), sorted(leaves)

def reduce_parallel(V,F,r,t):
    c=dict(t)
    kids={v:[u for u in V if u and u[:-1]==v] for v in V if v not in F}
    for v in reversed(V):
        if v in kids: c[v]=1/sum(1/(r[u]+c[u]) for u in kids[v])
    mu={():Q(1)}
    for v in V[1:]: mu[v]=mu[v[:-1]]*c[v[:-1]]/(r[v]+c[v])
    return c,mu,kids

def matrix(V,F,r,t):
    index={v:i for i,v in enumerate(V)}
    n=len(V); m=n+len(F)
    K=[[Q(0) for _ in range(m)] for _ in range(m)]
    def edge(i,j,R):
        w=1/R
        K[i][i]+=w; K[j][j]+=w; K[i][j]-=w; K[j][i]-=w
    for v in V[1:]: edge(index[v[:-1]],index[v],r[v])
    for i,v in enumerate(F): edge(index[v],n+i,t[v])
    return K

def schur(K,drop):
    n=len(K); done=set()
    K=[row[:] for row in K]
    for k in drop:
        assert K[k][k]>0
        neigh=[i for i in range(n) if i!=k and i not in done and K[i][k]]
        pivot=K[k][k]
        for i,j in product(neigh,repeat=2): K[i][j]-=K[i][k]*K[k][j]/pivot
        done.add(k)
    keep=[i for i in range(n) if i not in done]
    return [[K[i][j] for j in keep] for i in keep]

def source_response(V,F,r,t):
    K=matrix(V,F,r,t)
    L=schur(K,range(1,len(V)))
    C=1/L[0][0]
    mu=[-v*C for v in L[0][1:]]
    return C,mu

def prefix(u,v):
    n=0
    for a,b in zip(u,v):
        if a!=b: break
        n+=1
    return u[:n]

def check_network(V,F,r,t):
    c,mu,kids=reduce_parallel(V,F,r,t)
    C,mu2=source_response(V,F,r,t)
    eq(C,c[()],'Schur/current')
    for v,p in zip(F,mu2): eq(p,mu[v],'Schur/current')
    for v,S in kids.items():
        eq(sum(mu[u] for u in S),mu[v],'Schur/current')
        for u in S: eq(mu[v]*c[v]-mu[u]*c[u],mu[u]*r[u],'Schur/current')
    L=schur(matrix(V,F,r,t),range(len(V)))
    g=[[sum(r[p[:k]] for k in range(1,len(p)+1)) + (t[u] if u==v else Q(0))-C
        for v in F for p in (prefix(u,v),)] for u in F]
    for row in g: eq(sum(x*mu[v] for x,v in zip(row,F)),0,'Green')
    n=len(F)
    for i,j in product(range(n),repeat=2):
        eq(sum(L[i][k]*g[k][j] for k in range(n)),int(i==j)-mu[F[i]],'Green')
    for v,S in kids.items():
        for u in S[1:]:
            f=[mu[u]*(w[:len(u)]==S[0])-mu[S[0]]*(w[:len(u)]==u) for w in F]
            h=mu[v]*c[v]
            for i,w in enumerate(F):
                eq(sum(L[i][j]*f[j] for j in range(n))*h,mu[w]*f[i],'Haar')
    for order in (1,2):
        trace=(sum(g[i][i]*mu[w] for i,w in enumerate(F)) if order==1 else
               sum(g[i][j]**2*mu[u]*mu[v] for (i,u),(j,v) in product(enumerate(F),repeat=2)))
        eq(trace,sum((len(S)-1)*(mu[v]*c[v])**order for v,S in kids.items()),'traces')
    return C,mu

rng=Random(1271)
for k in range(75):
    V,F=tree(rng,k%8+1)
    r={v:Q(rng.randrange(1,8),rng.randrange(1,6)) for v in V[1:]}
    t={v:Q(rng.randrange(1,8),rng.randrange(1,6)) for v in F}
    s={v:(r[v] if k%2 else r[v]+Q(rng.randrange(-3,4),60)) for v in r}
    z={v:t[v]+Q(rng.randrange(-4,5),40) for v in F}
    C,mu=check_network(V,F,r,t)
    D,nu=check_network(V,F,s,z)
    a=sum(mu[v]*nu[v]*(s[v]-r[v]) for v in r)
    b=sum(mu[v]*nu[v]*(z[v]-t[v]) for v in t)
    eq(D-C,a+b,'error transfer')
    if k%2:
        eps=max(abs(z[v]-t[v]) for v in F)
        eq(abs(D-C)<=eps*sum(mu[v]*nu[v] for v in F),True,'error transfer')
V=[(),(0,),(1,)]
F=V[1:]
C,mu=check_network(V,F,{v:Q(1) for v in F},{(0,):Q(1),(1,):Q(1,2)})
eq((C,mu[(0,)],mu[(1,)]),(Q(6,7),Q(3,7),Q(4,7)),'Schur/current')
print(f'75 tree pairs plus two-branch check; {sum(checks.values())} exact rational checks: {checks}')
