from fractions import Fraction as F
from itertools import product
from collections import Counter
from R183_FINITE_SECTOR_MODEL import basis, projector, sparse_rank
checks=Counter()
def check(h,k):
    assert h,k
    checks[k]+=1

def dot(x,y):
    if len(x)>len(y): x,y=y,x
    return sum((a*y.get(e,0) for e,a in x.items()),F(0))

def mode(v,b,j,N):
    x={}
    for r in range(1,N-len(v)+1):
        for w in product(range(b), repeat=r):
            a=1 if w[0]<j else -j if w[0]==j else 0
            if a: x[v+w]=F(a,b**(r-1))
    return x

def model(q,N, matrices=False):
    E=[w for n in range(1,N+1) for w in product(range(q),repeat=n)]
    roots=[()]+[w for w in E if len(w)<N]
    M={(v,b,j):mode(v,b,j,N) for v in roots for b in range(2,q+1) for j in range(1,b)}
    norm={k:dot(x,x) for k,x in M.items()}
    for (v,b,j),x in M.items():
        check(norm[v,b,j]>0,'nonzero')
        check(sum(x.get(v+(i,),0) for i in range(q))==0,'rootBalance')
        for g in x:
            if len(g)<N: check(x[g]==sum(x.get(g+(i,),0) for i in range(q)), 'Kirchhoff')
        for a in range(2,b+1):
            for l in range(1,a):
                c=dot(M[v,a,l],M[v,b,l])/norm[v,b,l]
                check(c!=0,'crossAlphabetNonzero')
                check(dot(M[v,a,l],x)==(c*norm[v,b,j] if l==j else 0),'crossAlphabetDiagonal')
    if matrices:
        for v in roots:
            for b in range(2,q+1):
                P=projector(basis(E,v,b,N))
                ks=[(u,b,j) for u in roots if u[:len(v)]==v and all(c<b for c in u[len(v):]) for j in range(1,b)]
                for i,e in enumerate(E):
                    for l,f in enumerate(E):
                        s=sum((M[k][e]*M[k][f]/norm[k] for k in ks if e in M[k] and f in M[k]),F(0))
                        check(P[i][l]==s,'primitiveProjectorDecomposition')
    keys=list(M); parent=list(range(len(keys)))
    def find(a):
        while parent[a]!=a:
            parent[a]=parent[parent[a]];a=parent[a]
        return a
    for i,k in enumerate(keys):
        for j in range(i):
            if dot(M[k],M[keys[j]]): parent[find(i)]=find(j)
            checks['overlapPair']+=1
    groups={}
    for i,k in enumerate(keys): groups.setdefault(find(i),[]).append(k)
    idx={e:i for i,e in enumerate(E)}
    sizes=[sparse_rank({idx[e]:a for e,a in M[k].items()} for k in group) for group in groups.values()]
    check(sum(sizes)==q**N-1,'spansHarmonic')
    print(q,N,'blocks',dict(sorted(Counter(sizes).items())), 'dimA',sum(s*s for s in sizes),'dimComm',len(sizes),flush=True)
    return Counter(sizes)

if __name__=='__main__':
    for q,N in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2),(4,3),(5,2),(3,4)]:
        got=model(q,N,matrices=(q,N) in [(2,2),(3,2),(3,3),(4,2)])
        expected={(3,2):{1:5,3:1},(3,3):{1:14,3:1,9:1},(4,2):{1:8,7:1}}.get((q,N))
        if expected:check(got==expected,'ClaudeBlocks')
    print('PASS',sum(checks.values()),dict(checks))
