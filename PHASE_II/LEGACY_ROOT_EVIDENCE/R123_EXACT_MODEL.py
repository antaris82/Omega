from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(123)
counts={}
def check(v,label):
    assert v,label
    counts[label]=counts.get(label,0)+1
def words(q,n): return product(range(q),repeat=n)
def clip(x,d): return max(-d,min(d,x))
def soft(x,d): return x-clip(x,d)
for q in range(1,7):
    for h in range(1,5):
        for _ in range(8):
            U={w:Q(rng.randrange(-15,16),rng.randrange(1,12)) for j in range(h+1) for w in words(q,j)}
            E=[sum((U[w]-U[w[1:]])**2 for w in words(q,j+1)) for j in range(h)]
            for n in range(h+1):
                for k in range(h-n+1):
                    W=sum((Q(1,q**(j+1)) for j in range(n,n+k)),Q(0))
                    C=Q(1,q**(n+k))*sum((U[w]-U[w[k:]])**2 for w in words(q,n+k))
                    P=Q(1,q**(n+k))*sum(sum((q**(n+k-i))*(U[w[i:]]-U[w[i+1:]])**2 for i in range(k)) for w in words(q,n+k))
                    check(P==sum(E[n:n+k]),'primitive_path_average')
                    check(C<=W*P,'weighted_cylinder_window')
                    check((q-1)*W+Q(1,q**(n+k))==Q(1,q**n),'geometric_exact')
                    if q>1: check(C<=Q(1,q**n*(q-1))*sum(E),'geometric_global')
            # independently check localized capacity at arbitrary selected nodes
            b=Q(rng.randrange(-3,4),3)
            U.update({w:b for w in words(q,h)})
            for d in range(h):
                for v in words(q,d):
                    I=sum((U[t+v]-U[t[1:]+v])**2 for j in range(1,h-d+1) for t in words(q,j))
                    check((q-1)*(U[v]-b)**2<=I,'localized_capacity')
for _ in range(1600):
    d=Q(rng.randrange(0,10),rng.randrange(1,20))
    x,y=[Q(rng.randrange(-20,21),rng.randrange(1,12)) for _ in range(2)]
    check(x-soft(x,d)==clip(x,d),'residual_identity')
    check(abs(clip(x,d)-clip(y,d))<=abs(x-y),'clip_contraction')
    check(abs(clip(x,d)-clip(y,d))<=2*d,'clip_range')
    if abs(x)<=d: check(soft(x,d)==0,'threshold_zero')
# Finite probes of a tree with arbitrary omissions; include exterior and non-selected branches.
for _ in range(400):
    q=rng.randrange(1,5); h=3
    sel={w:Q(rng.randrange(-15,16),rng.randrange(1,10)) for j in range(h+1) for w in words(q,j)}
    # ordinary forward words here, one omitted child at each selected node
    def U(w):
        if w==(-1,): return Q(0)
        for i,c in enumerate(w):
            if c==q: return sel[w[:i]]
        return sel[w]
    es=[((-1,),())]+[(w,w+(c,)) for j in range(h) for w in words(q,j) for c in range(q+1)]
    # Side descendant edges are included explicitly.
    es += [(w+(q,),w+(q,0)) for j in range(h) for w in words(q,j)]
    F=rng.sample(es,rng.randrange(len(es)+1)); A=set(rng.sample(es,rng.randrange(len(es)+1)))
    d=Q(1,2**rng.randrange(0,10))
    cost=lambda e:(U(e[0])-U(e[1]))**2
    residual=lambda e:(clip(U(e[0]),d)-clip(U(e[1]),d))**2
    check(sum(map(residual,F))<=len(A)*(2*d)**2+sum(cost(e) for e in F if e not in A),'global_probe_error')
    check(all(soft(U(w+(q,)),d)==soft(U(w),d) for j in range(h) for w in words(q,j)),'side_constant')
    k=rng.randrange(0,10)
    j=0
    while len(A)*(2*Q(1,2**j))**2>Q(1,2**(k+1)): j+=1
    check(len(A)*(2*Q(1,2**j))**2<=Q(1,2**(k+1)),'precision_selection')
print('R123 EXACT MODEL PASS:',sum(counts.values()),'checks')
for key,val in sorted(counts.items()):print(key,val)
