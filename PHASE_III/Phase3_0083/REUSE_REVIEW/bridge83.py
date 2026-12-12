# Prüft: (i) Σ a_v N_v = −grad(a) (Einlauf: Elternpotential 0), (ii) Gram(N) = Dirichlet-Laplace (q+1 / −1 / 0),
# (iii) E(Σ a N) = E0(a) + a_root^2 >= cLow*Σa^2, (iv) Schur-Pivots d_m = q + (q−1)/(q^{m+1}−1) (Elimination von den Blättern her)
from fractions import Fraction as Fr
import random; random.seed(83); n=0
def words(q,D):
    out=[()]; lvl=[()]
    for _ in range(D): lvl=[w+(c,) for w in lvl for c in range(q)]; out+=lvl
    return out
for q,K in ((2,5),(3,4),(4,3),(5,3)):
    inner=words(q,K-1); edges=['e']+[w for w in words(q,K) if w!=()]; ix={e:i for i,e in enumerate(edges)}
    def N(v):
        r=[Fr(0)]*len(edges); r[ix['e'] if v==() else ix[v]]-=1
        for c in range(q): r[ix[v+(c,)]]+=1
        return r
    NR={v:N(v) for v in inner}
    for v in inner:
        for w in inner:
            g=sum(a*b for a,b in zip(NR[v],NR[w]))
            adj = (len(w)==len(v)+1 and w[:-1]==v) or (len(v)==len(w)+1 and v[:-1]==w)
            assert g==(q+1 if v==w else (-1 if adj else 0)); n+=1
    cLow=Fr((q-1)**2,2*(q+1))
    for t in range(20):
        a={v:Fr(random.randint(-6,6),random.randint(1,3)) for v in inner}
        X=[sum(a[v]*NR[v][j] for v in inner) for j in range(len(edges))]
        pot=lambda w: a.get(w,Fr(0))
        for e in edges:
            grad = pot(()) - 0 if e=='e' else pot(e)-pot(e[:-1])
            assert X[ix[e]]==-grad; n+=1
        E=sum(x*x for x in X); E0=sum((pot(w)-pot(w[:-1]))**2 for w in edges[1:])
        assert E==E0+pot(())**2 and E>=cLow*sum(x*x for x in a.values()); n+=2
    # Schur: eliminiere Blätter-nahe Ebenen; Pivot auf Tiefe K−1−m
    d=Fr(q+1); 
    for m in range(K):
        assert d==q+Fr(q-1,q**(m+1)-1) and d>q; n+=1
        d=q+1-Fr(q)/d
print("PASS bridge83:",n)
