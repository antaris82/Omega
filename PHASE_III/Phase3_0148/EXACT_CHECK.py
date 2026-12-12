"""Independent exact finite models; not a check of Lean elaboration."""
from fractions import Fraction as F
from itertools import product
count=0
def check(p):
    global count
    assert p
    count+=1
c,d=F(4,5),F(3,5)
# Finite window with cyclic boundary, only used away from the boundary.
M=12
keys=['h']+[('i',k) for k in range(M)]+[('r',k) for k in range(M)]
def unit(k):return {j:F(j==k) for j in keys}
def add(x,y,a=1,b=1):return {k:a*x[k]+b*y[k] for k in keys}
def image(k):
    if k=='h':return add(unit('h'),unit(('r',0)),c,d)
    t,j=k
    if t=='i':return add(unit('h'),unit(('r',0)),-d,c) if j==0 else unit(('i',j-1))
    return unit(('r',j+1)) if j+1<M else unit(('i',M-1))
cols={k:image(k) for k in keys}
def dot(x,y):return sum(x[k]*y[k] for k in keys)
def L(x):return {k:sum(cols[j][k]*x[j] for j in keys) for k in keys}
def B(x):return {k:dot(cols[k],x) for k in keys}
for i,j in product(keys,repeat=2):check(dot(cols[i],cols[j])==F(i==j))
h=unit('h'); i=unit(('i',0));check(B(h)==add(h,i,c,-d))
check(add(h,B(h),c/d,-1/d)==i)
for j in range(M-1):check(B(unit(('i',j)))==unit(('i',j+1)))
for j in range(M-1):check(L(unit(('r',j)))==unit(('r',j+1)))
# Dimension of intersections over consecutive times, from exact two-column constraints.
def rank2(rows):
    nz=[(a,b) for a,b in rows if a or b]
    return 0 if not nz else 2 if any(nz[0][0]*b-nz[0][1]*a for a,b in nz) else 1
for op in (L,B):
    a,b=h,i;rows=[]
    for t,dim in enumerate((2,1,0,0)):
        rows += [(a[k],b[k]) for k in keys if k not in ('h',('i',0))]
        check(2-rank2(rows)==dim)
        a,b=op(a),op(b)
# Abstract same-stage set projection model of nested and disjoint sectors.
# Nodes themselves are atoms of the model, not CNNA Haar modes.
W=[w for n in range(5) for w in product(range(2),repeat=n)]
def sector(u):return {w for w in W if w[:len(u)]==u}
for u in W:
    for v in W:
        A,C=sector(u),sector(v)
        check(A&C==C&A)
        if v[:len(u)]==u:
            for w in W:
                if w[:len(v)]==v:
                    B0=sector(w);X=A-C;Y=C-B0
                    check(not X&Y);check(X|Y==A-B0)
        core=A-set().union(*(sector(u+(j,)) for j in range(2)))
        for w in core:check((1 if w in C else -1)**2==1)
print(f'PASS {count} exact rational / finite set assertions')
