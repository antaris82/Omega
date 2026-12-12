"""Exact comparison arithmetic on the existing rational response evaluator.
No Lean elaboration. The universal word bound is analytic; the tests are finite.
"""
from pathlib import Path
import sys
from itertools import product
from copy import deepcopy
from fractions import Fraction as F
import random
sys.path.insert(0,str(Path(__file__).resolve().parents[2]/'Phase3_0161'/'ANALYTIC_EVIDENCE'))
from EXACT_HORIZON import Field,bank,build,prefix_set,cone

def zero_like(a,b):
    return a.dot(a)+b.dot(b)-2*a.dot(b)==0

def exact_regional():
    rng=random.Random(162)
    elementary=word_tests=0
    for n in range(5):
        # Fixed region at word 00, arity 4. Arbitrary depths are allowed in it.
        w=(0,)*(3+2*n); marks=[bank(b,n,0) for b in (False,True)]
        probe=(w+(1,0,0,0),4)
        controller=((0,0),4)
        # Fixed, finite-depth alphabet; all physical arities 2 through 6.
        shallow=[(a,b) for k in range(3) for a in product(range(2),repeat=k) for b in range(2,7)]
        roots=[p[0] for p in marks]+[a for p in marks for a,b in p[1]]+[probe[0],controller[0]]+[a for a,b in shallow]
        internal=prefix_set(roots)
        l,r=[build(internal,p) for p in marks]
        assert l.dot(l)==r.dot(r)==1 and l.dot(r)==0
        for x in (l,r):
            y=deepcopy(x);y.apply(*controller,False);assert zero_like(x,y)
        assert cone(*controller,probe[0]) and probe[1]<=controller[1]
        pl,pr=deepcopy(l),deepcopy(r);pl.apply(*probe,True);pr.apply(*probe,True)
        a,b=l.dot(pl),l.dot(pr);assert 2*a*b==F(47,1024)
        for cut in shallow:
            y=deepcopy(l);y.apply(*cut,True);assert abs(l.dot(y))==1 and y.dot(y)==1
            elementary+=1
        for j in range(8):
            word=[rng.choice(shallow) for _ in range(rng.randrange(1,13))]
            x,y=deepcopy(l),deepcopy(r)
            for cut in word:x.apply(*cut,True);y.apply(*cut,True)
            assert abs(l.dot(x))==1 and l.dot(y)==0
            # Any same-alphabet final sector read: the cross term vanishes.
            cut=rng.choice(shallow);x.apply(*cut,False);y.apply(*cut,False);assert x.dot(y)==0
            word_tests+=1
        print(f'age={n} fixed cone support both marks; moving contrast={2*a*b}; shallow generators={len(shallow)}; words=8',flush=True)
    print(f'PASS {elementary} exact shallow generator checks, {word_tests} finite word/cut checks, 5 fixed-cone contrasts',flush=True)

def exact_compression():
    rng=random.Random(161);count=0
    for _ in range(160):
        # Independent exact orthogonal comparisons, not the Omega evaluator.
        A=[[F(i==j) for j in range(4)] for i in range(4)]
        for _ in range(4):
            v=[F(rng.randrange(-4,5)) for _ in range(4)];s=sum(x*x for x in v)
            if s==0:continue
            H=[[F(i==j)-2*v[i]*v[j]/s for j in range(4)] for i in range(4)]
            A=[[sum(H[i][k]*A[k][j] for k in range(4)) for j in range(4)] for i in range(4)]
        a,b,d=A[0][0],A[0][1],A[1][1];delta=2*a*b
        assert a*a+b*b<=1 and d*d+b*b<=1
        assert delta*delta<=4*b*b<=4*min(1-a*a,1-d*d)
        count+=1
    print(f'PASS {count} rational orthogonal compression comparisons',flush=True)
if __name__=='__main__':
    exact_compression()
    exact_regional()
