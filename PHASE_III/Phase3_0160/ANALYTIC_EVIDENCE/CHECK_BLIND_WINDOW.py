"""Exact rational regression of the dimension and leverage bound; not a kernel proof."""
import random
import sympy as s
from pathlib import Path
import sys

def check(C,n,N):
    L=s.Matrix.vstack(*(C[:,2*(n-j):2*(n+N-j)] for j in range(n+1)))
    ns=L.nullspace(); d=len(ns); assert d>=2*N-4*(n+1)
    if d<2: return d
    V=s.Matrix.hstack(*ns); Q=V*(V.T*V).inv()*V.T
    assert Q*Q==Q and L*Q==s.zeros(L.rows,Q.cols) and s.trace(Q)==d
    i=max(range(2*N),key=lambda j:Q[j,j]); q=Q[i,i]
    assert q>=1-s.Rational(2*(n+1),N) and q>0
    x=Q[:,i]; assert x.dot(x)==q and x[i]**2/x.dot(x)==q
    y=next(v-x*(x.dot(v)/q) for v in ns if v-x*(x.dot(v)/q)!=s.zeros(2*N,1))
    assert y[i]==0 and L*y==s.zeros(L.rows,1)
    return d

rng=random.Random(160)
count=0
for n in range(3):
    N=2*(n+1)+2
    for _ in range(10):
        C=s.Matrix(4,2*(n+N),lambda i,j:rng.randint(-3,3))
        check(C,n,N); count+=1
print(f'PASS {count} exact rational stacked-matrix regressions (abstract comparison models)')
if '--actual' in sys.argv:
    sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Phase3_0158/ANALYTIC_EVIDENCE'))
    from EXACT_HORIZON import prec,prefix_set,build,Field
    n=0; N=3; origin=-2*(n+N)
    slots=[(b,t) for t in range(1,n+N+1) for b in (False,True)]
    inp=[prec(b,t,origin) for b,t in slots]
    four=[(0,)*(-origin)+w for w in [(0,),(1,),(0,0),(0,1)]]
    internal=prefix_set([a for a,_ in inp]+[a for _,ops in inp for a,_ in ops]+four)
    f=[build(internal,x) for x in inp]; e=[Field(internal,a) for a in four]
    C=s.Matrix([[s.Rational(x.dot(y)) for y in f] for x in e])
    print('PASS actual rational response evaluator, three-round rank/nullity:',check(C,n,N))
