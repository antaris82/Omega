"""Exact rational checks of analytic comparison forms; no Lean execution.
Forward-word chart (opposite list storage from Lean). Base arities are actual arities.
"""
from fractions import Fraction as F
from itertools import product, combinations
from collections import defaultdict

checks = 0
def check(x):
    global checks
    assert x
    checks += 1

def words(p, m):
    return [w for k in range(m+1) for w in product(range(p), repeat=k)]
def pref(u,v): return len(u)<=len(v) and v[:len(u)]==u
def C(p,f): return F((p-1)*(f-p),p*p*(f-1))
def K(p,f): return C(p,f)**2*p/(1-F(p)**-3)
def Kinf(p): return F((p-1)**2,p**3-1)
def S(p,m): return sum(F(p)**(-2*j) for j in range(m+1))
def bare(p,u,v,k=F(1)):
    if u==v: return F(0)
    if pref(u,v) or pref(v,u): return k*F(p)**(-2*abs(len(u)-len(v)))
    return F(0)
def dressed(p,u,v,m,N=None,k=F(1)):
    b=bare(p,u,v,k)
    if not b: return b
    j=max(len(u),len(v))
    fac=F(p)**(-3*(m-j))/((p-1)*S(p,m))
    if N is not None: fac*=1-F(p)**(-(N-m))
    return b*(1+fac)

def graph(ws, fn):
    g={w:{} for w in ws}
    for u,v in combinations(ws,2):
        x=fn(u,v)
        if x:g[u][v]=g[v][u]=x
    return g

def eliminate(g,drop):
    g={u:dict(r) for u,r in g.items()}
    for w in drop:
        a=g.pop(w);den=sum(a.values());check(den>0)
        for u in a:del g[u][w]
        for u,v in combinations(a,2):
            c=g[u].get(v,F(0))+a[u]*a[v]/den
            g[u][v]=g[v][u]=c
    return g

def res(g,u,v):
    t=eliminate(g,[w for w in g if w not in (u,v)])
    return 1/t[u][v]
def quartet(g,ws):
    a,b,c,d=ws
    return (res(g,a,b)+res(g,c,d),res(g,a,c)+res(g,b,d),res(g,a,d)+res(g,b,c))

# Finite depth Schur complements, independent leaf elimination.
for p in range(2,7):
    for N in range(1,4):
        ws=words(p,N);g=graph(ws,lambda u,v:bare(p,u,v))
        for m in range(N):
            t=eliminate(g,reversed([w for w in ws if len(w)>m]))
            for u,v in combinations(t,2):check(t[u].get(v,0)==dressed(p,u,v,m,N))
# Infinite free traces satisfy transitivity exactly on every tested window.
for p in range(2,7):
    for m in range(1,4):
        ws=words(p,m);g=graph(ws,lambda u,v:dressed(p,u,v,m))
        for k in range(m):
            t=eliminate(g,reversed([w for w in ws if len(w)>k]))
            for u,v in combinations(t,2):check(t[u].get(v,0)==dressed(p,u,v,k))
# Exact infinite-window quartet and sharp scope of zero sibling conductance.
g=graph(words(2,2),lambda u,v:dressed(2,u,v,2,k=K(2,3)))
q=quartet(g,[(),(0,),(0,0),(0,1)])
check(q==(F(272944,1665),F(239792,1665),F(239792,1665)))
print('infinite-free quartet',q)
check(dressed(2,(),(0,),2)==F(23,84))
check(dressed(2,(0,),(0,0),2)==F(37,84))
check(dressed(2,(),(0,0),2)==F(37,336))
g=graph(words(2,1),lambda u,v:bare(2,u,v))
check(eliminate(g,[()])[(0,)][(1,)]==F(1,8))
print('arbitrary elimination counterexample',F(1,8))

# Exact arity increment coefficient, telescoping and tail upper bound.
for p in range(2,33):
    ci=F(p-1,p*p)
    for f in range(p,p+65):
        delta=C(p,f+1)-C(p,f)
        check(delta==F((p-1)**2,p*p*f*(f-1)))
        check(0<delta<=ci)
        check(C(p,f)<ci)
        check(ci-C(p,f)==F((p-1)**2,p*p*(f-1)))
        for k in (1,2,7):
            s=sum((C(p,j+1)-C(p,j))**2 for j in range(f,f+k))
            check(s<=delta*(ci-C(p,f)))
    check(Kinf(p)==ci**2*p/(1-F(p)**-3))
    dp=Kinf(p)*(F(1,p-1)+F(1,p*p-1))
    check(dp==F(p+2,(p+1)*(p*p+p+1)))
    check(dp<F(1,p*p))
for m in range(2,101):
    s=sum(Kinf(p)*(F(1,p-1)+F(1,p*p-1)) for p in range(m+1,m+101))
    check(s<F(1,m))

# First-order binary/ternary compressed entries from the actual R249 readouts.
# Off-diagonal subtraction removes the identity sector on descendant blocks.
ws=words(2,2);size=len(ws);idx={w:i for i,w in enumerate(ws)}
mat=[]
for k in (2,3):
    for v in product(range(2),repeat=k):
        a=[(-1)**v[len(u)]*F(2)**(-(k-len(u)-1)) if len(u)<k and pref(u,v) else F(0) for u in ws]
        mat.append([[C(2,3)*a[i]*a[j] if i!=j else F(0) for j in range(size)] for i in range(size)])
W=[[sum(A[i][j]**2 for A in mat) for j in range(size)] for i in range(size)]
W2=[[sum(W[i][k]*W[k][j] for k in range(size)) if i!=j else F(0) for j in range(size)] for i in range(size)]
for i,j in combinations(range(size),2):
    v=sum((A[i][k]*B[k][j])**2 for A in mat for B in mat for k in range(size))
    check(v==W2[i][j])
check(W[idx[(0,)]][idx[(1,)]]==0)
check(W2[idx[(0,)]][idx[(1,)]]==F(81,1048576))
check(W2[idx[(0,)]][idx[(1,)]]>0)
print('second-order sibling conductance',W2[idx[(0,)]][idx[(1,)]])
g2=graph(ws,lambda u,v:W2[idx[u]][idx[v]])
print('second-order quartet',quartet(g2,[(),(0,),(0,0),(0,1)]))
gsum=graph(ws,lambda u,v:W[idx[u]][idx[v]]+W2[idx[u]][idx[v]])
print('combined quartet',quartet(gsum,[(),(0,),(0,0),(0,1)]))
# All quartet tests for first-, second-order and sum; no inference from one quartet.
for name,net in [('first',graph(ws,lambda u,v:W[idx[u]][idx[v]])),('second',g2),('combined',gsum)]:
    distances={frozenset((u,v)):res(net,u,v) for u,v in combinations(ws,2)}
    r=lambda u,v:distances[frozenset((u,v))]
    failures=0
    for a,b,c,d in combinations(ws,4):
        z=sorted([r(a,b)+r(c,d),r(a,c)+r(b,d),r(a,d)+r(b,c)])
        failures+=z[-1]!=z[-2]
    print(name,'fourpoint failures',failures,'of',len(list(combinations(ws,4))))
    check(failures>0)

# Positive sibling conductance survives prefix traces (no cancellation in Schur).
t=eliminate(g2,reversed([w for w in ws if len(w)>1]));check(t[(0,)][(1,)]>=W2[idx[(0,)]][idx[(1,)]])

# Free energy and degree bounds, second-order energy control, and l2 gap.
for p in (2,3,4,5):
    ws=words(p,2);g=graph(ws,lambda u,v:bare(p,u,v));D=F(1,p-1)+F(1,p*p-1)
    g2=graph(ws,lambda u,v:sum(c*g[w].get(v,0) for w,c in g[u].items()))
    H=(F(p,(p-1)**2)-F(p*p,(p*p-1)**2))/(p-1)
    for u in g:
        check(sum(g[u].values())<=D)
        check(sum(g2[u].values())<=D**2)
    for k in range(7):
        x={w:F((-1)**(i+k)*(i+k+1),i+2*k+1) for i,w in enumerate(ws)}
        E=lambda a:sum(a[u].get(v,0)*(x[u]-x[v])**2 for u,v in combinations(ws,2))
        e=E(g);e2=E(g2);et=sum((x[w]-x[w[:-1]])**2 for w in ws if w)
        check(F(1,p*p)*et<=e<=H*et)
        check(e2<=4*D*e)
        # Counting-space test with zero outside the finite support, not a free trace.
        etw=et+p*sum(x[w]**2 for w in ws if len(w)==2)
        check(etw>=F((p-1)**2,4*p)*sum(v*v for v in x.values()))
        # Discrete degree argument: lower bound on resistance for distinct points.
        check(D>0)
print('PASS',checks)
