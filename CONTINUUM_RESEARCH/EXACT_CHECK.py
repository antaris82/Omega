from fractions import Fraction as Q
from itertools import product
import random
rng=random.Random(20261202)
counts={}
def ck(label,p):
    assert p,label
    counts[label]=counts.get(label,0)+1

def energy(x):return sum(t*t for t in x)
def unit(n):
    t=[Q(rng.randint(-6,6),rng.randint(1,7)) for _ in range(n-1)]
    s=energy(t);return [2*a/(1+s) for a in t]+[(1-s)/(1+s)]
def pair(x,y):return sum(a*b for a,b in zip(x,y))
for n in range(2,8):
    for _ in range(30):
        x,y=unit(n),unit(n)
        ck('unit',energy(x)==energy(y)==1)
        p,q=[a*a for a in x],[b*b for b in y]
        d=energy([a-b for a,b in zip(x,y)])
        for mask in product([0,1],repeat=n):
            m=sum(a*z for a,z in zip(p,mask))
            tail=sum(a*(1-z) for a,z in zip(p,mask))
            ck('exact omitted mass',m+tail==1)
            if m:
                r=[a*z/m for a,z in zip(p,mask)]
                ck('renormalised TV',sum(abs(a-b) for a,b in zip(p,r))/2==tail)
            s=[2*z-1 for z in mask]
            ck('signed pairing',sum(c*(a-b) for a,b,c in zip(p,q,s))==pair([c*(a+b) for a,b,c in zip(x,y,s)],[a-b for a,b in zip(x,y)]))
        tv=sum(abs(a-b) for a,b in zip(p,q))/2
        ck('TV squared',tv*tv<=d)
        # Arbitrary grouping; common orthogonal coordinate blocks.
        labels=[rng.randrange(3) for _ in range(n)]
        P=[sum(p[i] for i in range(n) if labels[i]==j) for j in range(3)]
        Qs=[sum(q[i] for i in range(n) if labels[i]==j) for j in range(3)]
        ck('coarse TV',sum(abs(a-b) for a,b in zip(P,Qs))/2<=tv)
# Counterexamples: incomplete resolution, normalization at zero, no common measurement.
ck('countercase incomplete',sum([Q(0)])!=1)
ck('countercase different resolution',Q(1)**2>energy([Q(0),Q(0)]))
# Independent primitive F(x)=a*x*x/2+b*x and integral of square.
for q in range(2,8):
    for n in range(4):
        cells=q**n; h=Q(1,cells)
        for a,b in [(Q(1),Q(0)),(Q(-3,7),Q(5,9)),(Q(0),Q(4))]:
            err=Q(0)
            for i in range(cells):
                lo,hi=i*h,(i+1)*h
                mean=(a*(hi*hi-lo*lo)/2+b*h)/h
                sq=a*a*(hi**3-lo**3)/3+a*b*(hi**2-lo**2)+b*b*h
                err+=sq-mean*mean*h
            ck('affine step L2',err==a*a/(12*cells*cells))
for k,v in sorted(counts.items()):print(k,v)
print('PASS',sum(counts.values()),'exact finite-model assertions; not Lean execution')
