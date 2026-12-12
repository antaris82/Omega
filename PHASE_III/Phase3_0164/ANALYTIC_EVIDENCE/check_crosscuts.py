from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import sys

legacy = Path(sys.argv[1])
namespace = {"F": F, "lru_cache": lru_cache}
source = legacy.read_text().split("# Edge (0, child endpoint, 0), radial cone (1, root, arity).", 1)[1]
source = source.split("# Exact source-formula consistency:", 1)[0]
exec(compile(source, str(legacy), "exec"), namespace)
edge, cone, vector, vip, cross = (namespace[k] for k in ("edge","cone","vector","vip","cross_vectors"))

def block(a,w,first,second):
    terms=[]
    for c,sgn in ((first,1),(second,-1)):
        v=w+(c,)
        terms.extend([(edge(v),sgn*F(a-1,a)),(cone(a,v),sgn*F(a-1,a))])
    return vector(terms)

def flag_energy(a,d,h,cutoff,branches):
    w=(0,)*d
    x=block(a,w,*branches)
    if h<=d:
        roots=[(0,)*h]
    else:
        roots=[w+(c,)+s for c in branches for s in product(range(a),repeat=h-d-1)]
    energy=F(0)
    for u in roots:
        for c in range(cutoff):
            v=u+(c,)
            staged={}
            for p in range(max(2,c+1),cutoff):
                for q in range(p+1,cutoff+1):
                    e,f=cross((p,u,q,v))
                    a1,a2=vip(f,x),vip(e,x)
                    if a1 or a2:
                        staged[p,q]=vector([(t,k*a1) for t,k in e]+[(t,-k*a2) for t,k in f])
            if not staged:
                continue
            flags={(p+i,q+j) for p,q in staged for i,j in product(range(2),repeat=2) if p+i<=cutoff and q+j<=cutoff}
            for p,q in flags:
                y=vector([(t,k*sgn) for i,j,sgn in [(0,0,1),(0,1,-1),(1,0,-1),(1,1,1)]
                          for t,k in staged.get((p-i,q-j),())])
                energy+=vip(y,y)
    return energy/vip(x,x)

for a in [2,3,4,6,9,12]:
    d=4
    cuts=list(range(d+3))
    vals=[flag_energy(a,d,h,max(a+2,7),(a-2,a-1)) for h in cuts]
    if a==2:
        assert vals[:d]==[0]*d and vals[d]>=F(7,64)
    else:
        p=a-1
        for h,e in zip(cuts[:d],vals[:d]):
            assert e<=F(8,p)*F(1,p**(2*(d-h-1)))
            assert e*p**(2*(d-h-1)) == vals[d-1]
        assert vals[d]<=F(6,a)+F(6,p)
        assert sum(vals)<=F(27,p)
    for h,e in zip(cuts[d+1:],vals[d+1:]):
        assert e<=F(4,a**(h-d))
        assert e*a**(h-d-1) == vals[d+1]
    all_grades = vals[d] + vals[d+1]/(1-F(1,a))
    if a>2:
        all_grades += vals[d-1]/(1-F(1,(a-1)**2))
        assert all_grades <= F(27,a-1)
    print(f"arity {a:2d} | grades -4..+2: "+", ".join(f"{float(e):.8g}" for e in vals)
          +f" | all-grade sum at the indicated finite arity cap: {all_grades} (≈ {float(all_grades):.8g})")

for d in range(1,5):
    for a in range(3,8):
        for h in range(d):
            assert flag_energy(a,d,h,a+2,(0,1))>=0
print("PASS: exact rational full-tail evaluations; finite flag/height windows.")
