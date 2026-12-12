from collections import Counter
from fractions import Fraction
from itertools import product, combinations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'modelle'))
from dtn import unit_tree, inverse, laplacian, terminal_matrix, actual_paths

counts=Counter()
by_dist={}
by_response={}
for n in range(1,6):
    for code in product(range(n),repeat=max(n-2,0)):
        edges=unit_tree(code,n) if n>1 else []
        M=laplacian(n,edges)
        P={i:actual_paths(n,edges,i) for i in range(n)}
        d=lambda u,v:len(P[u][v])-1
        counts['trees']+=1
        for m in range(1,n+1):
            for terminals in combinations(range(n),m):
                raw=terminal_matrix(M,terminals)
                for T in dict.fromkeys((terminals,terminals[::-1])):
                    ix=[terminals.index(i) for i in T]
                    D=tuple(tuple(raw[i][j] for j in ix) for i in ix)
                    ds=tuple(tuple(d(i,j) for j in T) for i in T)
                    a=T[0]
                    K=tuple(tuple(Fraction(d(a,i)+d(a,j)-d(i,j),2) for j in T) for i in T)
                    assert all(sum(row)==0 for row in D)
                    G=inverse([list(row[1:]) for row in D[1:]])
                    assert tuple(tuple(row) for row in G)==tuple(row[1:] for row in K[1:])
                    for i,j in product(range(m),range(1,m)):
                        assert sum(K[i][v]*D[v][j] for v in range(m))==(i==j)
                        counts['green_matrix_actions']+=1
                    for i,j in product(range(1,m),repeat=2):
                        val=sum(D[i][u]*K[u][v]*D[v][j] for u,v in product(range(m),repeat=2))
                        assert val==D[i][j]
                        counts['nonanchor_double_sum']+=1
                    for i in range(1,m):
                        assert D[i][0]==-sum(D[i][j] for j in range(1,m))
                    assert D[0][0]==-sum(D[0][j] for j in range(1,m))
                    if ds in by_dist:
                        assert D==by_dist[ds]
                        counts['distance_to_response_pairs']+=1
                    else: by_dist[ds]=D
                    addresses={(i,k):P[a][T[i]][k] for i in range(m) for k in range(d(a,T[i])+1)}
                    if D in by_response:
                        otherds,otheradd,otherdist,othert,othern=by_response[D]
                        assert ds==otherds and addresses.keys()==otheradd.keys()
                        counts['response_to_distance_pairs']+=1
                        if n!=othern: counts['different_total_vertex_counts']+=1
                        # Construct the matching solely by the common (label,depth) code.
                        phi={}
                        psi={}
                        for addr,x in addresses.items():
                            y=otheradd[addr]
                            if x in phi: assert phi[x]==y
                            if y in psi: assert psi[y]==x
                            phi[x]=y;psi[y]=x
                        assert set(phi)==set(addresses.values()) and set(phi.values())==set(otheradd.values())
                        assert all(phi[T[i]]==othert[i] for i in range(m))
                        for x,y in product(phi,repeat=2):
                            assert d(x,y)==otherdist[phi[x],phi[y]]
                            counts['isometry_pairs']+=1
                        for x in phi:
                            candidates=[y for y in psi if all(otherdist[y,j]==d(x,i) for i,j in zip(T,othert))]
                            assert candidates==[phi[x]]
                            counts['unique_matches']+=1
                    else:
                        hull=set(addresses.values())
                        by_response[D]=(ds,addresses,{(i,j):d(i,j) for i,j in product(hull,repeat=2)},T,n)
                    counts['labelled_realizations']+=1
print('PASS Rev19 exact comparative matrix model',dict(counts),'distinct_response_profiles',len(by_response))
