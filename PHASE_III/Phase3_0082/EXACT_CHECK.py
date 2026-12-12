from fractions import Fraction as Q
from itertools import product, combinations
from random import Random

rng = Random(82)
count = 0

def check(p):
    global count
    assert p
    count += 1

def dot(x, y):
    return sum((a*b for a,b in zip(x,y)), Q(0))

def solve(G,b):
    A = [list(row)+[v] for row,v in zip(G,b)]
    n = len(A)
    for i in range(n):
        j = next(j for j in range(i,n) if A[j][i])
        A[i],A[j] = A[j],A[i]
        v = A[i][i]
        A[i] = [x/v for x in A[i]]
        for j in range(n):
            if j != i:
                c = A[j][i]
                A[j] = [x-c*y for x,y in zip(A[j],A[i])]
    return [row[-1] for row in A]

# Finite cut model: empty word represents the incoming edge; others represent
# selected edges indexed by their target words. A normal at v is -e_v+sum e_vc.
for q,N in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,2)]:
    words = [w for k in range(N+1) for w in product(range(q),repeat=k)]
    idx = {w:i for i,w in enumerate(words)}
    normals=[]
    for w in words:
        if len(w)==N:
            continue
        v=[Q(0)]*len(words)
        v[idx[w]]=Q(-1)
        for c in range(q):
            v[idx[w+(c,)]]=Q(1)
        normals.append(v)
    G=[[dot(v,w) for w in normals] for v in normals]
    for _ in range(12):
        X=[Q(rng.randrange(-7,8),rng.randrange(1,8)) for _ in words]
        a=solve(G,[dot(X,n) for n in normals])
        V=[sum((c*n[i] for c,n in zip(a,normals)),Q(0)) for i in range(len(X))]
        W=[x-y for x,y in zip(X,V)]
        for n in normals: check(dot(W,n)==0)
        check(dot(X,W)==dot(W,W))
        check(dot(X,X)==dot(V,V)+dot(W,W))
        frontier=sum((W[idx[w]]**2 for w in words if len(w)==N),Q(0))
        tail=frontier/(q-1)
        check(tail<=dot(W,W)/(q-1))
        # Extend by uniform splitting; each new layer obeys conservation.
        layer={w:W[idx[w]] for w in words if len(w)==N}
        energy=Q(0)
        for j in range(1,4):
            nxt={w+(c,):v/q for w,v in layer.items() for c in range(q)}
            for w,v in layer.items():check(sum(nxt[w+(c,)] for c in range(q))==v)
            energy+=sum(v*v for v in nxt.values())
            check(energy==tail*(1-Q(1,q)**j))
            layer=nxt
        # Decompose extended flow into incoming radial flux and balanced part.
        alpha=W[0]
        U=[W[idx[w]]-alpha*Q(1,q)**len(w) for w in words]
        check(U[0]==0)
        for n in normals:check(dot(U,n)==0)
        for depth in range(N+1):check(sum(U[idx[w]] for w in words if len(w)==depth)==0)

# Root-indicator projection: explicitly sum exact energy and pairing to infinity.
for t in range(2,9):
    r=Q(1,t)
    subsets=[set(a) for k in range(t+1) for a in combinations(range(t),k)]
    for A in subsets:
        f=[Q(i in A)-Q(len(A),t) for i in range(t)]
        check(sum(f)==0)
        check((1-r)*dot(f,f)==(1-r)*Q(len(A)*(t-len(A)),t))
        for D in subsets:
            g=[Q(i in D)-Q(len(D),t) for i in range(t)]
            check((1-r)*dot(f,g)==(1-r)*(len(A&D)-Q(len(A)*len(D),t)))
        # first four shell sums with explicit geometric remainder
        c=[(1-r)*x for x in f]
        for H in range(1,5):
            partial=sum((dot(c,c)*r**d for d in range(H)),Q(0))
            check(partial+dot(c,c)*r**H/(1-r)==(1-r)*dot(f,f))
print(f'PASS {count} exact rational model assertions; no Lean kernel claim')
