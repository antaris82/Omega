"""Independent exact check of the actual staged TreeZ trace literals (not Lean elaboration)."""
from pathlib import Path
from fractions import Fraction as F
import re
from itertools import product
from CHECK_EXACT_ROUTING import step, LEFT, RIGHT, SIBLING, trace
D=Path(__file__).parent
labels={'base':'P','childL':'p','childR':'q','outerL':'L','outerR':'R'}
def readz(s):
    sign=-1 if '-' in s else 1
    if '𝟘' in s:return 0
    if '𝟙' in s:return sign
    assert 'TreeZ.ofN' in s,s
    base=next(v for k,v in [('TreeN.two',2),('TreeN.one',1),('TreeN.zero',0)] if k in s)
    return sign*(base+s.count('TreeN.succ'))
def sixstep(x,g):
    a,b,c,u,v=x
    return {'P':(6*a+u-v,6*b+2*u,6*c+2*v,-6*u,-6*v),
            'p':(-6*a,6*b+2*u,-6*c,-6*u,-6*v),
            'q':(-6*a,-6*b,6*c+2*v,-6*u,-6*v),
            'L':(-6*a,-6*b,-6*c,6*a+12*b+6*u,-6*v),
            'R':(-6*a,-6*b,-6*c,-6*u,-6*a+12*c+6*v)}[g]
checks=0
for name,word,initial,end in [('Descent',LEFT,(9,0,0,0,0),(0,9,0,0,0)),('Right',RIGHT,(9,0,0,0,0),(0,0,-9,0,0)),('Sibling',SIBLING,(0,9,0,0,0),(0,0,-9,0,0))]:
    rows=[]
    for line in (D/f'ExteriorFixed{name}.lean').read_text().splitlines():
        if re.match(r'^\s*\(\.[A-Za-z]+,',line):
            l,*vals=line.rstrip().rstrip(',').split(',');g=labels[l.strip()[2:]];assert len(vals)==5
            rows.append((g,tuple(map(readz,vals))))
    assert ''.join(g for g,y in rows)==word
    x=initial; peak=max(map(abs,x)); tr=[x]
    for g,y in rows:
        assert sixstep(x,g)==tuple(6*a for a in y)
        assert step(tuple(F(a,9) for a in x),g)==tuple(F(a,9) for a in y)
        x=y;peak=max(peak,*map(abs,x));checks+=1;tr.append(x)
    assert x==end
    assert all(v[3] or v[4] for v in tr[1:-1])
    print(name,'steps',len(rows),'scale 9','peak',peak,'endpoint',x)
assert checks==54
print('PASS',checks,'actual native trace rows')
# Reconstruct the tagged parallel schedule independently, using exactly the checked sibling trace.
rows=trace(SIBLING,(0,1,0,0,0)); schedule=[(0,SIBLING[0]),(1,SIBLING[0])]+[(i,g) for i in [0,1] for g in SIBLING[1:-1]]+[(0,SIBLING[-1]),(1,SIBLING[-1])]
seen=[0,0];count=0
for j,(i,g) in enumerate(schedule,1):
    assert g==SIBLING[seen[i]];seen[i]+=1
    if 2<=j<=46:
        assert all(rows[k][3] or rows[k][4] for k in seen)
        count+=1
assert seen==[24,24]
print('PASS',count,'two-lane nonzero-marker prefixes (exact trace data, not a carrier proof)')
# Binary eta ancestor recurrence; exact cross-Gram factorization at a fixed split.
def eta(w):
    return {w[:k]:F(1 if w[k]=='0' else -1,2**(len(w)-k-1)) for k in range(len(w))}
def dot(x,y):return sum((a*y.get(k,0) for k,a in x.items()),F(0))
count=0
for L in range(4):
    for a0 in product('01',repeat=L):
        a=''.join(a0);coef=dot(eta(a),eta(a))/4-1
        for i,j in product(range(4),repeat=2):
            for x,y in product(product('01',repeat=i),product('01',repeat=j)):
                u=a+'0'+''.join(x);v=a+'1'+''.join(y)
                assert dot(eta(u),eta(v))==F(1,2**(i+j))*coef
                count+=1
print('PASS',count,'exact cross-Gram pairs in the derived orthonormal Haar model')
