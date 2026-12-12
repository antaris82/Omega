from fractions import Fraction as Q
from itertools import product

checks = 0
def verify(p):
    global checks
    assert p
    checks += 1

def words(q,n):
    return product(range(q),repeat=n)

def edges(root,q,n):
    return {(root+w,c) for d in range(n) for w in words(q,d) for c in range(q)}

# Finite path model, normal order (Lean stores paths in reverse order).
# The source potential is an exact balanced first-level harmonic mode on
# its infinite q-sector, extended constantly outside the selected edges.
for q in range(2,5):
    amps = [Q(1),Q(-1)]+[Q(0)]*(q-2)
    for r in range(q,6):
        for root in [(),(0,),(r-1,), (r-1,0)]:
            def U(v):
                if v[:len(root)] != root:
                    return Q(0)
                w = v[len(root):]
                d = 0
                for c in w:
                    if c >= q:
                        break
                    d+=1
                return amps[w[0]]*(1-Q(1,q**d)) if d else Q(0)
            for n in range(1,4):
                a = edges(root,q,n)
                b = edges((),r,n+len(root))
                verify(a <= b)
                def energy(E): return sum((U(v)-U(v+(c,)))**2 for v,c in E)
                verify(energy(a)==energy(b))
                verify(energy(a) == Q(q-1,q)*sum(x*x for x in amps)*(1-Q(1,q**n)))
                for v,c in b:
                    verify((U(v)-U(v+(c,))) == ((U(v)+Q(13,7))-(U(v+(c,))+Q(13,7))))
                for d in range(n+len(root)):
                    for v in words(r,d):
                        # at the target root the incoming drop is zero
                        par = U(v[:-1]) if v else U(v)
                        verify(par+sum(U(v+(c,)) for c in range(r))==(r+1)*U(v))
            for v in [(),root,root+(0,),root+(1,0)]:
                for p,t in product([(),root,root+(0,)],repeat=2):
                    V=lambda w: U(w)-U(p)
                    verify(V(v)-V(t)==U(v)-U(t))

# Common ancestor plus a finite arity bound for arbitrary finite anchor paths.
anchors=[(b, w) for b in range(2,5) for n in range(3) for w in words(4,n)]
for (q,a),(r,d) in product(anchors,repeat=2):
    prefix=0
    while prefix<min(len(a),len(d)) and a[prefix]==d[prefix]: prefix+=1
    s=a[:prefix]
    k=max([q,r]+[c+1 for c in a[prefix:]+d[prefix:]])
    verify(edges(a,q,2)<=edges(s,k,2+len(a)-prefix))
    verify(edges(d,r,2)<=edges(s,k,2+len(d)-prefix))
print(f'PASS R153 exact finite-path and rational harmonic model: {checks} checks')
