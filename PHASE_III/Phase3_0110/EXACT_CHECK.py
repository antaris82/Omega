from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter

checks = Counter()
def check(label, condition):
    assert condition, label
    checks[label] += 1

def words(p,n):
    return [w for k in range(n+1) for w in product(range(p),repeat=k)]
def prefix(u,v):
    return len(u)<=len(v) and v[:len(u)]==u

def trace(p,m,N,ell):
    r=F(1,p*p)
    W=words(p,N); keep=words(p,m)
    nodes=list(range(-ell,0))+W
    def c(u,v):
        if isinstance(u,int):
            return r**(abs(u-v) if isinstance(v,int) else len(v)-u)
        if isinstance(v,int): return c(v,u)
        return r**abs(len(u)-len(v)) if prefix(u,v) or prefix(v,u) else F(0)
    g={u:{v:c(u,v) for v in nodes if u!=v and c(u,v)} for u in nodes}
    for x in reversed([u for u in nodes if u not in keep]):
        neighbors=list(g[x]); d=sum(g[x].values())
        for u,v in combinations(neighbors,2):
            t=g[x][u]*g[x][v]/d
            g[u][v]=g[v][u]=g[u].get(v,0)+t
        for u in neighbors: del g[u][x]
        del g[x]
    return g

def formula(p,m,ell,N=None):
    a=F(1,p*p-1)*(1-(F(1,p*p)**ell if ell is not None else 0))
    W=a+sum(p**(2*i) for i in range(m+1))
    t=F(1,(p-1)*p**(2*m))*(1-(F(1,p)**(N-m) if N is not None else 0))
    h=[a*F(1,p**(2*i))+t*a*p**(2*i)*p**(m-i)/W for i in range(m+1)]
    H=sum(p**i*h[i] for i in range(m+1))
    def c(u,v):
        if len(u)>len(v): u,v=v,u
        i,j=len(u),len(v)
        direct=F(1,p**(2*(j-i)))+t*p**(2*i+2*j+m-j)/W if prefix(u,v) else F(0)
        return direct+(h[i]*h[j]/H if H else 0)
    return c

for p in range(2,5):
    for N in range(1,4):
        for m in range(N+1):
            for ell in range(4):
                g=trace(p,m,N,ell); c=formula(p,m,ell,N)
                for u,v in combinations(words(p,m),2):
                    check('finite past and future trace',g[u].get(v,0)==c(u,v))
for p,x,y in [(2,F(7,216),F(14,27)),(3,F(13,6048),F(39,224))]:
    c=formula(p,1,None)
    check('reported sibling',c((0,),(1,))==x)
    check('reported root-child',c((),(0,))==y)
    check('reported ratio',x/y==F(1,p**4))
M=[F(0)]*3
for p in range(2,65):
    K=F((p-1)**2,p**3-1)
    for k in range(3): M[k]+=K*F(1,p**(2*(k+1)))
    check('all arity determinant',M[0]*M[2]-M[1]**2>0 if p>2 else M[0]*M[2]==M[1]**2)
for p in range(2,9):
    def ev(i): return [F(1) if j==i else F(-1,p-1) for j in range(p)]
    def dot(u,v): return F(p-1,p)*sum(x*y for x,y in zip(u,v))
    for i,j in product(range(p),repeat=2):
        d=dot(ev(i),ev(j)); check('actual evaluation Gram',d==(1 if i==j else F(-1,p-1)))
        A=[[F(p-1,p)*x*y for y in ev(i)] for x in ev(j)]
        B=[[F(p-1,p)*x*y for y in ev(0)] for x in ev(0)]
        check('unit outer norm',sum(x*x for row in A for x in row)==1)
        AB=[[sum(A[a][k]*B[k][b] for k in range(p)) for b in range(p)] for a in range(p)]
        check('outer contraction',sum(x*x for row in AB for x in row)==dot(ev(i),ev(0))**2)
    for depth in range(1,5):
        w=tuple(i%p for i in range(depth))
        def eta(w): return {w[:i]:(w[i],F(1,p**(len(w)-i-1))) for i in range(len(w))}
        E=eta(w); norm=sum(a*a for _,a in E.values())
        for s in range(5):
            v=w+(0,)*s; G=eta(v)
            pair=sum(a*G[k][1]*dot(ev(i),ev(G[k][0])) for k,(i,a) in E.items())
            check('eta descendant pairing',pair==norm*F(1,p**s))
            for f in range(p+1,p+5):
                C=F((p-1)*(f-p),p*p*(f-1))
                residual=C*F(1,p**s)-C*C*pair
                check('residual algebra',residual==F(1,p**s)*C*(1-C*norm))
print('PASS',sum(checks.values()),dict(checks))
