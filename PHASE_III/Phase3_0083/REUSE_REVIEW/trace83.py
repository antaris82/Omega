# Martingal-/Balanceeigenschaft der Randdaten h(v)=U(v)-w_v/(q-1) für Kirchhoff-Flüsse oberhalb der Front
from fractions import Fraction as Fr
import random; random.seed(832); n=0
def words(q,D):
    out=[()]; lvl=[()]
    for _ in range(D): lvl=[w+(c,) for w in lvl for c in range(q)]; out+=lvl
    return out
for q,N in ((2,5),(3,3),(4,3)):
    for t in range(15):
        # zufälliger Kirchhoff-Fluss bis Tiefe N: freie Wahl der Kinderflüsse bis auf Summenbedingung
        w={}; w0=Fr(random.randint(-4,4)) if t%2 else Fr(0); w[()]=w0   # w[()] = Einlauf der Wurzel
        for v in words(q,N-1):
            xs=[Fr(random.randint(-6,6),random.randint(1,3)) for _ in range(q-1)]; xs.append(w[v]-sum(xs))
            for c in range(q): w[v+(c,)]=xs[c]
        U={(): Fr(0)}
        for v in words(q,N):
            if v!=(): U[v]=U[v[:-1]]-w[v]            # Drop = U(parent)-U(child) = Fluss
        h={v: U[v]-w[v]/(q-1) for v in words(q,N)}
        for v in words(q,N-1):
            assert h[v]==sum(h[v+(c,)] for c in range(q))/q; n+=1
        assert h[()]==U[()]-w0/(q-1); n+=1        # Wurzel: Mittelwert = U(root) genau dann, wenn Einlauf 0 (nach Abzug von α·R)
print("PASS trace83:",n)
