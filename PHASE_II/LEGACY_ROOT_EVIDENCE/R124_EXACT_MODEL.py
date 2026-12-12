"""Exact finite rational cross-checks only; not a Lean build or reals proof."""
from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(124)
counts={}
def check(test,label):
    assert test,label
    counts[label]=counts.get(label,0)+1
def words(q,h): return list(product(range(q),repeat=h))
def qsum(xs): return sum(xs,Q(0))
def val(): return Q(rng.randrange(-50,51),rng.randrange(1,52))
def clip(x,d): return max(-d,min(x,d))
def soft(x,d): return x-clip(x,d)
def eps(k): return Q(1,2**k)
# A finite observation of the global selected tree with extra side cones.
# Side cones are represented by two omitted labels and their continuations;
# all of their edges have zero gradient by the side-constant extension.
for q in range(1,5):
  for H in range(1,4):
    T=[w for n in range(H+1) for w in words(q,n)]
    allT=T+words(q,H+1)
    edges=[(None,())]+[(w,w+(c,)) for w in T for c in range(q)]
    edges += [(w,w+(c,)) for w in T for c in (q,q+1)]
    edges += [(w+(c,),w+(c,0)) for w in T for c in (q,q+1)]
    def extend(f,x):
      if x is None: return Q(0)
      for i,c in enumerate(x):
        if c>=q: return f.get(x[:i],Q(0))
      return f.get(x,Q(0))
    def drop(f,e): return extend(f,e[0])-extend(f,e[1])
    for _ in range(28):
      S={w for w in T if rng.randrange(3)==0}
      f={w:val() for w in S}
      d=eps(rng.randrange(1,8))
      g={w:f[w]+Q(rng.randrange(-8,9),8)*d for w in S}
      A={((w[:-1] if w else None),w) for w in S}|{(w,w+(c,)) for w in S for c in range(q)}
      for e in edges:
        if e not in A:
          check(drop(f,e)==0 and drop(g,e)==0,'fixed_cover_zero')
        check(abs(drop(f,e)-drop(g,e))<=2*d,'uniform_to_edge')
      check(qsum((drop(f,e)-drop(g,e))**2 for e in edges)<=4*len(A)*d*d,'uniform_to_energy')
      cut={w:soft(f[w],d) for w in S}
      residual={w:f[w]-cut[w] for w in S}
      probe={e for e in edges if rng.randrange(3)==0}
      tail=qsum(drop(f,e)**2 for e in edges if e not in probe)
      for e in edges:
        check(abs(drop(residual,e))<=abs(drop(f,e)),'clip_lipschitz')
        check(abs(drop(residual,e))<=2*d,'clip_uniform')
      check(qsum(drop(residual,e)**2 for e in edges)<=4*len(probe)*d*d+tail,'soft_energy_bound')
      # Fixed finite gradient cover provides a tail witness for f from g.
      check(qsum(drop(f,e)**2 for e in edges if e not in A)<=qsum((drop(f,e)-drop(g,e))**2 for e in edges),'tail_from_approximation')
      # A single canonical threshold sequence, not a sequence of chosen witnesses.
      k=rng.randrange(0,7)
      j=0
      while 4*len(A)*eps(j)**2>eps(k+1): j+=1
      for n in range(j,j+4):
        check(4*len(A)*eps(n)**2<=eps(k+1),'precision_monotone')
        r={w:clip(f[w],eps(n)) for w in S}
        check(qsum(drop(r,e)**2 for e in edges)<=eps(k),'canonical_stage_error')
# Haar pairings use normalized cylinder weights.  These are not energy pairings.
for q in range(1,7):
  for n in range(0,4):
    W=words(q,n); W1=words(q,n+1)
    for _ in range(18):
      f={w:val() for w in W1}; g={w:val() for w in W}; h={w:val() for w in W}
      a={w:qsum(f[w+(c,)] for c in range(q))/q for w in W}
      d={w:f[w]-a[w[:-1]] for w in W1}
      def pair(level,ff,gg): return qsum(ff(w)*gg(w) for w in words(q,level))/q**level
      check(pair(n+1,lambda w:g[w[:-1]],lambda w:h[w[:-1]])==pair(n,g.__getitem__,h.__getitem__),'refinement_isometry')
      for w in W:
        check(qsum(d[w+(c,)] for c in range(q))==0,'haar_balance')
      check(pair(n+1,lambda w:g[w[:-1]],d.__getitem__)==0,'haar_orthogonal')
      check(pair(n+1,f.__getitem__,f.__getitem__)==pair(n,a.__getitem__,a.__getitem__)+pair(n+1,d.__getitem__,d.__getitem__),'haar_norm_split')
# Gauge and non-branching obstructions: literal pointwise null boundary cannot
# be characterized by energy approximation without anchoring and q >= 2.
for k in range(11):
    N=2**k
    d=[Q(1)-max(Q(0),Q(1)-Q(i,N)) for i in range(N+2)]
    check(qsum((d[i+1]-d[i])**2 for i in range(N+1))==Q(1,N),'unary_counterexample')
    check(d[-1]==1,'unary_nonzero_limit_trace')
print('R124 exact finite rational checks:')
for k,n in sorted(counts.items()): print(k,n)
print('TOTAL PASS',sum(counts.values()))
print('Scope: finite rational observation models; no Lean/kernel claim, no proof for arbitrary reals.')
