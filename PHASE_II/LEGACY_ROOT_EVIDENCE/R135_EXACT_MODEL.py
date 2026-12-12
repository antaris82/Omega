from fractions import Fraction as F
from itertools import product, combinations
from functools import lru_cache

# Finite canonical q-ary charts, forward-order tuples (reverse Lean words).
# A mode is extended constantly on omitted children; incoming edge to the
# chosen chart root contributes zero for these modes. No infinite solver assumed.
checks = 0
def check(p):
    global checks
    assert p
    checks += 1
@lru_cache(None)
def words(q,n):
    return list(product(range(q),repeat=n))
def prefix(u,v):return v[:len(u)]==u
def potential(q,u,a,w):
    if not prefix(u,w) or len(w)<=len(u):return F(0)
    return a[w[len(u)]]*(1-F(1,q**(len(w)-len(u))))
def boundary(u,a,w):
    return a[w[len(u)]] if prefix(u,w) and len(w)>len(u) else F(0)
def pair(q,n,f,g):return sum(f(w)*g(w) for w in words(q,n))/F(q**n)
def gradient(q,u,a,w):return potential(q,u,a,w)-potential(q,u,a,w[:-1])
def cut(q,n):return [w for j in range(1,n+1) for w in words(q,j)]
def amps(q):
    return [tuple(F(x) for x in (1,-1)+ (0,)*(q-2)),tuple(F(x+1) for x in range(q)),
            tuple(F(x) for x in range(q-1))+(-F(sum(range(q-1))),)]
for q in (2,3,4):
    nodes=[w for n in range(3) for w in words(q,n)]
    for u,v in product(nodes,repeat=2):
        cu={w for w in words(q,3) if prefix(u,w)}
        cv={w for w in words(q,3) if prefix(v,w)}
        check(bool(cu&cv)==(prefix(u,v) or prefix(v,u)))
        check((u!=v)==(not(cu&cv) or (u!=v and (prefix(u,v) or prefix(v,u)))))
    for u in nodes:
        n=len(u); d=n+1
        for a in amps(q):
            f=lambda w:boundary(u,a,w)
            norm=sum(x*x for x in a)/F(q**d)
            E=(1-F(1,q))*sum(x*x for x in a)
            check(pair(q,d,f,f)==norm)
            check((q-1)*q**n*norm==E)
            for k in (0,1,2):
                H=d+k
                U=lambda w:potential(q,u,a,w)
                check(all(U(w)==f(w)*(1-F(1,q**(k+1))) for w in words(q,H)))
                check(pair(q,H,lambda w:U(w)-f(w),lambda w:U(w)-f(w))==F(1,q**(2*(k+1)))*norm)
                check(pair(q,H,f,f)==norm)
                check(sum(gradient(q,u,a,w)**2 for w in cut(q,H))==E*(1-F(1,q**(H-n))))
            if sum(a)==0:
                for v in nodes:
                    check(potential(q,u,a,v[:-1])+sum(potential(q,u,a,v+(c,)) for c in range(q))==(q+1)*potential(q,u,a,v))
                for k in range(0,d):
                    for v in words(q,k):
                        check(sum(f(v+s) for s in words(q,d-k))==0)
    a=amps(q)[0]; b=amps(q)[-1]
    for u,v in combinations(nodes,2):
        H=max(len(u),len(v))+2
        f=lambda w:boundary(u,a,w); g=lambda w:boundary(v,b,w)
        check(pair(q,H,f,g)==0)
        check(sum(gradient(q,u,a,w)*gradient(q,v,b,w) for w in cut(q,H))==0)
    # finite family with one outer, two disjoint and one strictly nested mode
    roots=[(),(0,),(1,),(0,0)]
    aa=[a,b,a,b]
    H=4
    f=lambda w:sum(boundary(u,a,w) for u,a in zip(roots,aa))
    U=lambda w:sum(potential(q,u,a,w) for u,a in zip(roots,aa))
    norm=sum(sum(x*x for x in a)/F(q**(len(u)+1)) for u,a in zip(roots,aa))
    check(pair(q,H,f,f)==norm)
    E=sum((1-F(1,q))*sum(x*x for x in a)*(1-F(1,q**(H-len(u)))) for u,a in zip(roots,aa))
    check(sum((U(w)-U(w[:-1]))**2 for w in cut(q,H))==E)
    check(all(U(v[:-1])+sum(U(v+(c,)) for c in range(q))==(q+1)*U(v) for v in nodes))
    # Counterchecks: duplicated root and unbalanced inner block are not orthogonal in general.
    check(pair(q,2,lambda w:boundary((),a,w),lambda w:boundary((),a,w))>0)
    bad=tuple(F(1) for _ in range(q))
    check(pair(q,2,lambda w:boundary((),a,w),lambda w:boundary((0,),bad,w))!=0)
print(f'PASS R135 exact rational finite-chart model: {checks} assertions; no Lean kernel or infinite DtN validation.')
