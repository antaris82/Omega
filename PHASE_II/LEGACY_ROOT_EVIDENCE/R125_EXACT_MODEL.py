"""Finite exact rational counterchecks of R125's estimates; not a Lean proof."""
from fractions import Fraction as Q
from itertools import product
from random import Random
rng = Random(125)
counts = {}
def check(cond, label):
    assert cond, label
    counts[label] = counts.get(label, 0) + 1
def r(): return Q(rng.randrange(-30,31),rng.randrange(1,24))
def sq(x): return x*x
def eps(k): return Q(1, 2**k)
def words(q,n): return list(product(range(q),repeat=n))
def energy(f,F): return sum((sq(f(x)-f(y)) for x,y in F),Q(0))
for _ in range(3000):
    a,d=r(),r(); t=Q(rng.randrange(1,15),rng.randrange(1,15)); s=1/t
    check(t*sq(a+s*d)==t*sq(a)+s*sq(d)+2*a*d,'Young exact expansion')
    check(0<=t*sq(a)+s*sq(d)+2*a*d,'Young lower')
    check(sq(a+d)<=sq(a)+t*sq(a)+(1+s)*sq(d),'Young upper')
    n=rng.randrange(0,20); A=[r() for _ in range(n)]; D=[r() for _ in range(n)]
    EA=sum(map(sq,A),Q(0)); ED=sum(map(sq,D),Q(0)); E=sum((sq(x+y) for x,y in zip(A,D)),Q(0))
    check(E<=EA+t*EA+(1+s)*ED,'probe-independent perturbation')
    k=rng.randrange(0,15); i=0
    while EA*eps(i)>eps(k+1): i+=1
    t=eps(i);s=1/t;j=0
    while (1+s)*eps(j)>eps(k+1): j+=1
    check(t*EA+(1+s)*eps(j)<=eps(k),'uniform error budget')
for q in range(2,6):
  for depth in range(1,5):
    W=[w for n in range(depth) for w in words(q,n)]
    E=[(None,())]+[(w,w+(c,)) for w in W for c in range(q)]
    for _ in range(35):
      A=[r() for _ in range(q-1)]; A.append(-sum(A,Q(0)))
      def U(w): return Q(0) if not w else A[w[0]]*(1-Q(1,q**len(w)))
      V={w:r() for w in W}; Z={w:V[w] if rng.randrange(4) else Q(0) for w in W}
      def v(w): return V.get(w,Q(0))
      def z(w): return Z.get(w,Q(0))
      def d(w): return v(w)-z(w)
      S={e for e in E if z(e[0]) or z(e[1])}
      G={e for e in E if rng.randrange(3)==0}; H={e for e in E if rng.randrange(3)==0}
      F=S|G|H
      cross=sum(((U(x)-U(y))*(z(x)-z(y)) for x,y in F),Q(0))
      check(cross==0,'Kirchhoff on enlarged overlapping probes')
      M=energy(U,E); err=energy(d,E); t=eps(rng.randrange(0,8)); s=1/t
      check(energy(U,G)+energy(v,H)<=energy(lambda w:U(w)+v(w),F)+t*M+s*err,'closed variation probe gap')
      for w in rng.sample(W,min(8,len(W))):
        check((q-1)*sq(v(w))<=energy(v,E),'localized capacity')
      check(energy(lambda w:U(w)+z(w),F)==energy(U,F)+energy(z,F),'exact finite gap')
# Compatible q-adic cylinder pairings. Words use the same newest-label-first convention.
for q in range(1,6):
  for n in range(0,5):
    for _ in range(12):
      f={w:r() for w in words(q,n)}; g={w:r() for w in words(q,n)}
      def pair(f,g,h): return sum((f[w]*g[w] for w in words(q,h)),Q(0))/q**h
      def mean(f,h): return {w:sum((f[(c,)+w] for c in range(q)),Q(0))/q for w in words(q,h-1)}
      def lift(f,h): return {w:f[w[1:]] for w in words(q,h+1)}
      def detail(f,h):
        a=lift(mean(f,h),h-1);return {w:f[w]-a[w] for w in f}
      def decomp(f,g,h):
        acc=Q(0)
        while h:
          acc+=pair(detail(f,h),detail(g,h),h); f=mean(f,h);g=mean(g,h);h-=1
        return f[()]*g[()],acc
      expected=pair(f,g,n); c,D=decomp(f,g,n)
      check(expected==c+D,'recursive bilinear Haar identity')
      check(decomp(lift(f,n),lift(g,n),n+1)==(c,D),'Haar refinement invariance')
      check(pair(lift(f,n),lift(g,n),n+1)==expected,'refinement isometry')
      check(decomp(f,f,n)[1]>=0,'Haar details nonnegative')
print('R125 EXACT MODEL PASS',sum(counts.values()),'checks')
for name,n in counts.items(): print(f'{name}: {n}')
