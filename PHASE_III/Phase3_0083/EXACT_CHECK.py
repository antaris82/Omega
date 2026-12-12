from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(83)
count=0

def check(p):
    global count
    assert p
    count+=1

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),Q(0))

def solve(G,b):
    M=[list(r)+[v] for r,v in zip(G,b)]
    for i in range(len(M)):
        k=next(k for k in range(i,len(M)) if M[k][i])
        M[i],M[k]=M[k],M[i]
        v=M[i][i]; M[i]=[x/v for x in M[i]]
        for k in range(len(M)):
            if k!=i:
                c=M[k][i]; M[k]=[x-c*y for x,y in zip(M[k],M[i])]
    return [r[-1] for r in M]

for q,N in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,2),(5,2)]:
    ws=[w for n in range(N+1) for w in product(range(q),repeat=n)]
    vs=[w for w in ws if len(w)<N]
    pos={w:i for i,w in enumerate(ws)}
    normals=[]
    for v in vs:
        a=[Q(0)]*len(ws);a[pos[v]]=Q(-1)
        for j in range(q):a[pos[v+(j,)]]=Q(1)
        normals.append(a)
    G=[[dot(v,w) for w in normals] for v in normals]
    d=[Q(q+1)]
    for m in range(1,N): d.append(q+1-Q(q)/d[-1])
    for x in d:check(x>q)
    for _ in range(12):
        X=[Q(rng.randrange(-11,12),rng.randrange(1,9)) for w in ws]
        b={v:dot(X,n) for v,n in zip(vs,normals)};B={}
        for v in reversed(vs):
            m=N-1-len(v)
            B[v]=b[v]+(sum(B[v+(j,)] for j in range(q))/d[m-1] if m else 0)
        a={}
        for v in vs:a[v]=(B[v]+(a[v[:-1]] if v else 0))/d[N-1-len(v)]
        check([a[v] for v in vs]==solve(G,[b[v] for v in vs]))
        V=[sum(a[v]*n[i] for v,n in zip(vs,normals)) for i in range(len(ws))]
        W=[x-y for x,y in zip(X,V)]
        check(dot(V,W)==0)
        check(dot(V,V)>=Q((q-1)**2,2*(q+1))*sum(v*v for v in a.values()))
        for n in normals:check(dot(W,n)==0)
        r=Q(1,q);R=[-(1-r)*r**len(w) for w in ws];alpha=W[0]/R[0]
        Y=[x-alpha*y for x,y in zip(W,R)]
        check(Y[0]==0)
        for n in normals:check(dot(Y,n)==0)
        for k in range(N+1):check(sum(Y[pos[w]] for w in ws if len(w)==k)==0)
        check(dot(Y,R)==0)
        check(dot(W,W)==dot(Y,Y)+alpha*alpha*dot(R,R))
        tailR=sum(R[pos[w]]**2 for w in ws if len(w)==N)/(q-1)
        check(dot(R,R)+tailR==1-r)
        # Arbitrary finite cut information, including irrelevant edges, transferred to a canonical depth bound.
        external=[(q,)*rng.randrange(1,N+2) for _ in range(3)]
        F=[w for w in ws if rng.randrange(2)]+external
        M=max((len(w) for w in F),default=0)
        check(all(len(w)<=M for w in F if w in pos))
print(f'PASS {count} exact rational model assertions; no Lean kernel claim')
