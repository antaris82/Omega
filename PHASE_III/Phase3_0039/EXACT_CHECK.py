from itertools import product
from collections import deque
from fractions import Fraction as F

checks=0
def check(x):
 global checks
 assert x
 checks+=1

def stored_cap(x,y):
 # Mirrors the stored newest-first suffix recursion of G602.
 while x and y and x!=y:x=x[1:];y=y[1:]
 return len(x) if x==y else 0

def chronological_cap(x,y):
 return next((i for i,(a,b) in enumerate(zip(x,y)) if a!=b),len(x))

def graph(q,n):
 # Construct actual finite unit-edge tree; distances below via BFS, not LCA formula.
 adj={():[]};levels=[[()]]
 for _ in range(n):
  level=[]
  for x in levels[-1]:
   for c in range(q):
    y=x+(c,);adj[y]=[x];adj[x].append(y);level.append(y)
  levels.append(level)
 return adj,levels

def bfs(adj,x):
 d={x:0};todo=deque([x])
 while todo:
  u=todo.popleft()
  for v in adj[u]:
   if v not in d:d[v]=d[u]+1;todo.append(v)
 return d

def green_density(q,x,y):
 # Independent sum of scaled Haar block contributions at each prefix depth.
 # G696 diagonal increments q-1; first mismatch contributes -1, later terms vanish.
 return sum(q*(x[:j+1]==y[:j+1])-(x[:j]==y[:j]) for j in range(len(x)))

for q in range(2,5):
 adj,levels=graph(q,4)
 for n,level in enumerate(levels):
  for x in level:
   dx=bfs(adj,x)
   for y in level:
    k=chronological_cap(x,y);t=dx[y];g=green_density(q,x,x)+green_density(q,y,y)-green_density(q,x,y)-green_density(q,y,x)
    check(stored_cap(x[::-1],y[::-1])==k)
    check(t==2*(n-k))
    check(F(g,q-1)==(0 if x==y else t+F(2,q-1)))
    for m in (3,6):
     B=lambda i:F(4,m+2*i)
     upper=B(k);lower=upper-B(n)
     check(upper==F(4,m+2*n-t))
     check((lower==0)==(x==y))
     check(upper>0)
# Counterexamples: unequal-depth cap is not LCA in general; diagonal must not be shifted.
check(stored_cap((1,0),(0,))==0)
check(F(4,3+2*2)>0)
check(0!=F(2,3))
# Global unit edge metric: a rooted three-point chain fails the strong triangle inequality.
adj,_=graph(2,2);check(bfs(adj,())[ (0,0)]==2>max(bfs(adj,())[(0,)],bfs(adj,(0,))[(0,0)]))
print('PASS',checks,'exact model assertions; finite unit graph BFS, common depth, Green-density sum, capped rescaling; not Lean execution')
