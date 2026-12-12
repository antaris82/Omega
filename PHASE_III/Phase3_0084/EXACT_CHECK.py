"""Independent exact finite word-chart checks; not a Lean kernel test."""
from fractions import Fraction as Q
from itertools import product
import random

rng = random.Random(8401)
counts = {}
def check(k, condition):
    assert condition, k
    counts[k] = counts.get(k, 0) + 1

def words(q,n):
    return [w for k in range(n+1) for w in product(range(q),repeat=k)]

def solve(M,j):
    A = [[Q(v) for v in row]+[Q(y)] for row,y in zip(M,j)]
    n=len(A)
    for i in range(n):
        pivot=next(k for k in range(i,n) if A[k][i])
        A[i],A[pivot]=A[pivot],A[i]
        d=A[i][i]; A[i]=[x/d for x in A[i]]
        for k in range(n):
            if k!=i:
                c=A[k][i]; A[k]=[x-c*y for x,y in zip(A[k],A[i])]
    return [r[-1] for r in A]

def dot(x,y): return sum((a*b for a,b in zip(x,y)),Q(0))
def mul(M,x): return [dot(row,x) for row in M]

for q in range(1,5):
  for n in range(3):
    W=words(q,n); E=words(q,n+1); index={v:i for i,v in enumerate(W)}
    B=[[(-1 if e==v else 1 if e and e[1:]==v else 0) for v in W] for e in E]
    G=[[sum(B[k][i]*B[k][j] for k in range(len(E))) for j in range(len(W))] for i in range(len(W))]
    H=[[0 for _ in W] for _ in W]
    for v in W:
      i=index[v]
      if v:
        k=index[v[1:]]; H[i][i]+=1; H[k][k]+=1; H[i][k]-=1; H[k][i]-=1
      if len(v)==n: H[i][i]+=q
    for i,v in enumerate(W):
      for j,w in enumerate(W):
        check('gram',G[i][j]==H[i][j]+int(i==j==0))
    root=[Q(int(i==0)) for i in range(len(W))]
    w=solve(H,root)
    check('denominator',w[0]>0)
    for trial in range(8):
      a=[Q(rng.randrange(-7,8),rng.randrange(1,7)) for v in W]
      # Test the zero potential as a separate case.
      if trial==0: a=[Q(0) for v in W]
      f=lambda v:a[index[v]] if v in index else Q(0)
      d=mul(B,a)
      for e,de in zip(E,d):
        check('coordinate',de==(f(e[1:])-f(e) if e else -f(())))
      e0=sum((f(e[1:])-f(e))**2 for e in E if e)
      check('energy',dot(d,d)==e0+f(())**2)
      lo=Q((q-1)**2,2*(q+1))
      check('coercivity',dot(d,d)>=lo*dot(a,a))
      for v,row in zip(W,mul(G,a)):
        check('row',row==(q+1)*f(v)-(f(v[1:]) if v else 0)-sum(f((c,)+v) for c in range(q)))
      # Compare corrected finite core solution with an independently solved grounded system.
      j=[Q(rng.randrange(-5,6),rng.randrange(1,5)) for v in W]
      u=solve(H,j); k=u[0]/(1+w[0]); corr=[x-k*y for x,y in zip(u,w)]
      direct=solve(G,j)
      check('root_value',corr[0]==k)
      for i,z in enumerate(mul(G,corr)):
        check('solve',z==j[i]); check('direct',corr[i]==direct[i])
      # Independently evaluate finite co-moving point moves on the extended chart.
      # A move at v contributes on its cone except below its selected children.
      def co_moving(x):
        val=Q(0)
        for v,av in zip(W,a):
          if len(x)<len(v) or (v and x[-len(v):]!=v):continue
          extra=len(x)-len(v)
          if extra==0 or x[extra-1]>=q: val+=av
        return val
      for x in words(q+1,n+2):
        if all(c<q for c in x):
          check('selected_potential',co_moving(x)==f(x))
        else:
          # The oldest excluded label determines the last selected ancestor.
          k=max(i for i,c in enumerate(x) if c>=q)
          check('side_cone',co_moving(x)==f(x[k+1:]))
          if k==0 and f(x[1:]):check('zero_extension_counterexample',co_moving(x[1:])-0!=0)
print('PASS',sum(counts.values()),'exact assertions')
for k,v in sorted(counts.items()):print(k,v)
