from collections import Counter, deque
from itertools import product, permutations
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'modelle'))
from dtn import unit_tree

checks=Counter()
for n in range(2,6):
 for code in product(range(n),repeat=n-2):
  adj=[[] for _ in range(n)]
  for u,v,_ in unit_tree(code,n): adj[u].append(v);adj[v].append(u)
  P={}
  for a in range(n):
   P[a,a]=(a,);q=deque([a])
   while q:
    u=q.popleft()
    for v in adj[u]:
     if (a,v) not in P:P[a,v]=P[a,u]+(v,);q.append(v)
  E={p:{frozenset(e) for e in zip(w,w[1:])} for p,w in P.items()}
  D={p:len(w)-1 for p,w in P.items()}
  for a in range(n):
   C=[(s,k,P[a,s][k]) for s in range(n) for k in range(len(P[a,s]))]
   for s,k,x in C:
    assert E[a,x] <= E[a,s] and D[a,x]==k
    assert D[a,x]+D[x,s]==D[a,s]
    for y in range(n):
     assert (D[a,y]==D[a,x] and D[y,s]==D[x,s])==(x==y)
     checks['terminal_distance_uniqueness']+=1
    for t,l,y in C:
     c=len(E[a,s]&E[a,t]);m=min(k,l,c)
     assert (x==y)==(k==l and k<=c)
     assert len(E[a,x]&E[a,y])==m
     assert D[x,y]==k+l-2*m
     assert (y in adj[x])==(k+l-2*m==1)
     checks['code_pairs']+=1
   for s,x,y in product(range(n),repeat=3):
    if E[a,x]<=E[a,s] and E[a,y]<=E[a,s] and D[a,x]<=D[a,y]:
     assert E[a,x]<=E[a,y];checks['nested_prefix']+=1
   checks['trees_anchors']+=1
L=[f for k in range(4) for f in product(range(3),repeat=k)]
U=list(product((-1,0,1),repeat=3))
for f in L:
 cf=Counter(f)
 def T(u,C):return tuple(C[e]*u[e] for e in range(3))
 assert all(T(T(u,cf),cf)==T(u,cf) for u in U)==(len(set(f))==len(f))
 checks['idempotence_lists']+=1
 for g in L:
  cg=Counter(g)
  assert all(T(u,cf)==T(u,cg) for u in U)==(cf==cg)
  assert all(T(T(u,cg),cf)==T(T(u,cf),cg) for u in U)
  assert all(cf[e]*cg[e]==0 for e in range(3))==set(f).isdisjoint(g)
  checks['cut_list_pairs']+=1
for b in range(1,9):
 for A in product((False,True),repeat=b):
  for n in range(b):
   if A[n]:continue
   B=tuple(x or i==n for i,x in enumerate(A))
   assert sum(B)==sum(A)+1
   assert all(not x or y for x,y in zip(A,B))
   assert tuple(y and not x for x,y in zip(A,B))==tuple(i==n for i in range(b))
   checks['birth_masks']+=1
for b in range(2,5):
 for sigma in permutations(range(b)):
  fixed={a for a in range(b) if sigma[a]==a}
  words=[w for l in range(4) for w in product(range(b),repeat=l)]
  fw=[w for w in words if tuple(sigma[a] for a in w)==w]
  assert all((w in fw)==all(a in fixed for a in w) for w in words)
  assert any(w!=z and len(w)==len(z) for w in fw for z in fw)==(len(fixed)>=2)
  checks['fixed_permutations']+=1
print('PASS Rev18 exact model',dict(checks))
