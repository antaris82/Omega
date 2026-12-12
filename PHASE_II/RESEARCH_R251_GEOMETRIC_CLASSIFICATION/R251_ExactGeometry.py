from itertools import product
from fractions import Fraction

# Finite words in chronological order; all cuts truncated at a common absolute depth.
# This includes all tested anchor nodes and one more outgoing edge layer.
roots = [w for n in range(4) for w in product(range(4), repeat=n)]
anchors = [(w, p) for w in roots for p in range(2, 7)]
def edges(a):
    w,p=a
    return {(w+t,c) for n in range(4-len(w)) for t in product(range(p), repeat=n) for c in range(p)}
def reach(a,v):
    w,p=a
    return len(w)<=len(v) and v[:len(w)]==w and all(c<p for c in v[len(w):])
def le(a,b):
    return a[1]<=b[1] and reach(b,a[0])
def cross(a,b):
    return a[1]<b[1] and len(a[0])<len(b[0]) and reach(a,b[0])
E={a:edges(a) for a in anchors}
counts=dict(nested=0,disjoint=0,crossed=0,exception=0)
for a,b in product(anchors,repeat=2):
    ea,eb=E[a],E[b]
    overlap=not ea.isdisjoint(eb)
    comparable=le(a,b) or le(b,a)
    crossed=cross(a,b) or cross(b,a)
    assert (ea<=eb)==le(a,b)
    assert (eb<=ea)==le(b,a)
    assert overlap==(reach(a,b[0]) or reach(b,a[0]))
    assert crossed==(overlap and not comparable)
    assert sum((comparable,not overlap,crossed))==1
    if comparable: counts['nested']+=1
    elif not overlap: counts['disjoint']+=1
    else:
        counts['crossed']+=1
        u,v=(a,b) if cross(a,b) else (b,a)
        p,q,k=u[1],v[1],len(v[0])-len(u[0])
        lam=Fraction(q-p,(p+1)*(q-1))*(1-Fraction(1,p**(2*k)))
        assert (lam==Fraction(1,4))==((p,q,k)==(2,6,2))
        counts['exception']+=lam==Fraction(1,4)
print('EXACT finite cut checks:',len(anchors)**2,counts)
