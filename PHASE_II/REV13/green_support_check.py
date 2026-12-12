import sys
from pathlib import Path
from itertools import product
from collections import Counter, deque
from fractions import Fraction
import json
sys.path.insert(0, str(Path(__file__).resolve().parents[1]/'modelle'))
from green import tree_from_code, green_from_laplacian, vertex_component

def distances(n, edges):
    adj=[[] for _ in range(n)]
    for p,q in edges:
        adj[p].append(q); adj[q].append(p)
    result=[]
    for a in range(n):
        d={a:0}; todo=deque([a])
        while todo:
            p=todo.popleft()
            for q in adj[p]:
                if q not in d:
                    d[q]=d[p]+1; todo.append(q)
        result.append([d[t] for t in range(n)])
    return adj,result

counts=Counter()
for n in range(2,6):
    for code in product(range(n),repeat=n-2):
        edges=tree_from_code(code,n)
        adj,d=distances(n,edges)
        sides={e:vertex_component(edges,e[1],e) for e in edges}
        counts['trees']+=1
        for a in range(n):
            K=green_from_laplacian(n,edges,a)
            for p,q in edges:
                U=[K[p][x]-K[q][x] for x in range(n)]
                for x in range(n):
                    assert U[x]==int(a in sides[p,q])-int(x in sides[p,q])
                    counts['source_differences']+=1
                for u,v in edges:
                    z=U[u]-U[v]
                    assert z==int((p,q)==(u,v))
                    assert d[p][u]+d[q][v]-d[p][v]-d[q][u]==-2*z
                    counts['four_point_and_probe']+=1
                    for m in range(4):
                        # A cut list containing m copies of f and one copy of e.
                        F=[(u,v)]*m+[(p,q)]
                        Tdrop=sum(U[i]-U[j] for i,j in F if (i,j)==(u,v))
                        assert Tdrop==F.count((u,v))*z
                        counts['multiplicity']+=1
            for length in range(4):
                for B in product(range(n),repeat=length):
                    U=[sum((K[t][x] for t in B),Fraction(0)) for x in range(n)]
                    for p,q in edges:
                        z=U[p]-U[q]; cut=sides[p,q]
                        assert z==sum(int(a in cut)-int(t in cut) for t in B)
                        assert bool(z)==any((a in cut)!=(t in cut) for t in B)
                        counts['signed_count_and_support']+=1
                    # Free response on the anchor plus all sources: Kirchhoff at every other vertex.
                    for x in range(n):
                        I=sum(U[x]-U[y] for y in adj[x])
                        assert I==(sum(t==x for t in B) if a!=x else -sum(t!=a for t in B))
                        counts['kirchhoff']+=1
print(json.dumps(dict(counts),sort_keys=True))
