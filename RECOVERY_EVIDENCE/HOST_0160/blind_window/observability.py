"""Rank of the stacked past-cut map L for windows N <= 2(n+1) with the delivered exact evaluator."""
import sys
from pathlib import Path
sys.path.insert(0,str(Path(__file__).resolve().parent/'Phase3_0158/ANALYTIC_EVIDENCE'))
import sympy as s
from EXACT_HORIZON import prec,prefix_set,build,Field
def stacked(n,N):
    origin=-2*(n+N)
    slots=[(b,t) for t in range(1,n+N+1) for b in (False,True)]
    inp=[prec(b,t,origin) for b,t in slots]
    four=[(0,)*(-origin)+w for w in [(0,),(1,),(0,0),(0,1)]]
    internal=prefix_set([a for a,_ in inp]+[a for _,ops in inp for a,_ in ops]+four)
    f=[build(internal,x) for x in inp]; e=[Field(internal,a) for a in four]
    C=s.Matrix([[s.Rational(x.dot(y)) for y in f] for x in e])
    L=s.Matrix.vstack(*(C[:,2*(n-j):2*(n+N-j)] for j in range(n+1)))
    return C,L
if __name__=="__main__":
  for n,N in [(0,1),(0,2),(1,2),(1,3),(1,4),(2,5),(2,6)]:
      C,L=stacked(n,N)
      r=L.rank(); print(f'n={n} N={N}: rows {L.rows} cols {L.cols} rank {r} nullity {L.cols-r}  (counting bound {max(0,2*N-4*(n+1))})',flush=True)
      if n==2 and N==6:
          print('visible footprint rank of single delays s=1..', C.cols//2, ':', [C[:,2*k:2*k+2].rank() for k in range(C.cols//2)])
