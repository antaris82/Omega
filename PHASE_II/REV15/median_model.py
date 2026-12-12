from itertools import product
from collections import deque
from pathlib import Path
import sys
sys.path.insert(0,str(Path(__file__).resolve().parents[1]/'modelle'))
from dtn import unit_tree
checks=0
for n in range(2,6):
 for code in product(range(n),repeat=n-2):
  adj=[[] for _ in range(n)]
  for u,v,_ in unit_tree(code,n): adj[u].append(v);adj[v].append(u)
  paths={}
  for root in range(n):
   paths[root,root]=(root,);q=deque([root])
   while q:
    u=q.popleft()
    for v in adj[u]:
     if (root,v) not in paths:paths[root,v]=paths[root,u]+(v,);q.append(v)
  def edges(p):return {frozenset((u,v)) for u,v in zip(p,p[1:])}
  for root,a,s,t in product(range(n),repeat=4):
   def meet(u,v):return next(x for x in reversed(paths[root,u]) if x in paths[root,v])
   m=max((meet(a,s),meet(a,t),meet(s,t)),key=lambda x:len(paths[root,x]))
   assert edges(paths[a,m])==edges(paths[a,s])&edges(paths[a,t])
   assert len(paths[a,m])-1==len(edges(paths[a,s])&edges(paths[a,t]))
   for r in range(n):assert (r in paths[root,m])==(sum(r in paths[root,x] for x in (a,s,t))>=2)
   checks+=1
print('PASS median: rooted triples including repeats',checks)
