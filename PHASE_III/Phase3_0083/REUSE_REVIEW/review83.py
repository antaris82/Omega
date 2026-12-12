# Unabhängige Prüfung der drei Behauptungen des Corpus-Review 3.0083 (Fraction, eigenes Modell)
from fractions import Fraction as Fr
import random; random.seed(831); n=0
def ck(c,m):
    global n
    if not c: raise SystemExit("FAIL "+m)
    n+=1
def words(q,D):
    out=[()]; lvl=[()]
    for _ in range(D): lvl=[w+(c,) for w in lvl for c in range(q)]; out+=lvl
    return out
def solve(M,b):
    m=len(M); A=[r[:]+[x] for r,x in zip(M,b)]
    for c in range(m):
        p=next(i for i in range(c,m) if A[i][c]!=0); A[c],A[p]=A[p],A[c]; pv=A[c][c]; A[c]=[z/pv for z in A[c]]
        for i in range(m):
            if i!=c and A[i][c]!=0: f=A[i][c]; A[i]=[a-f*bb for a,bb in zip(A[i],A[c])]
    return [A[i][m] for i in range(m)]
# 1) G = H + e0 e0^T, H = L(T_{K-1}) + q D_rand; Sherman-Morrison a = u - u0/(1+w0) w
for q,K in ((2,5),(3,4),(4,3)):
    V=words(q,K-1); ix={v:i for i,v in enumerate(V)}; m=len(V)
    G=[[Fr(0)]*m for _ in V]; H=[[Fr(0)]*m for _ in V]
    for v in V:
        i=ix[v]; G[i][i]=Fr(q+1)
        deg = (0 if v==() else 1) + q          # Kanten in T_{K-1} plus Erdungs-Shunt q am Rand
        H[i][i]=Fr(deg)
        for c in range(q):
            w=v+(c,)
            if w in ix: j=ix[w]; G[i][j]=G[j][i]=H[i][j]=H[j][i]=Fr(-1)
        # Randschicht: Kinder nicht in T_{K-1}: Laplace-Grad zählt nur innere Kanten, Shunt q ersetzt sie
        if len(v)==K-1: H[i][i]=Fr((0 if v==() else 1))+q
        else: H[i][i]=Fr((0 if v==() else 1)+q)
    for v in V:
        for w in V:
            ck(G[ix[v]][ix[w]]-H[ix[v]][ix[w]]==(1 if v==w==() else 0),"G = H + e0 e0^T")
    e0=[Fr(1) if v==() else Fr(0) for v in V]; w=solve(H,e0)
    ck(w[0]>0,"w(0) > 0")
    for t in range(8):
        j=[Fr(random.randint(-5,5),random.randint(1,3)) for _ in V]; u=solve(H,j)
        a=[x-u[0]/(1+w[0])*y for x,y in zip(u,w)]
        ck(all(sum(G[i][k]*a[k] for k in range(m))==j[i] for i in range(m)),"G a = j")
        ck(a==solve(G,j),"Eindeutigkeit")
# 2) Vorzeichen: P_B N_A erste Ebene (1-1/t) f_A(c) im Drop-Konvention; Modus-Potential U_m = a_c (1 - t^-m), Drop parent-child
for t in (2,3,4,5):
    for mask in range(2**t):
        A={c for c in range(t) if mask>>c&1}; f=[Fr(1 if c in A else 0)-Fr(len(A),t) for c in range(t)]
        a=[-x for x in f]
        for c in range(t):
            U=lambda m: a[c]*(1-Fr(1,t**m))
            ck(U(0)-U(1)==(1-Fr(1,t))*f[c],"erste Kante = (1-1/t) f_A")
            for m in range(1,5):   # Erhaltung: Zufluss = t * Kind-Drop
                ck(U(m-1)-U(m)==t*(U(m)-U(m+1)),"gleichmäßige Teilung")
        # Grenzwert-Offset: Potential von N_A (gepinnt) minus Modus -> Konstante 1-|A|/t (für r242-Route)
        for c in range(t):
            UN=1-(1 if c in A else 0)          # U(parent)=0, Drop e_in=-1 => U(root)=1; Drop (root,c)=1_A(c)
            for m in range(1,8):
                dev=UN-a[c]*(1-Fr(1,t**m))-(1-Fr(len(A),t))
                ck(abs(dev)<=Fr(1,t**m),"Offset 1-|A|/t, Abweichung ≤ t^-m")
# 3) Randdaten h(v) = U(v) - w_v/(q-1), Schwanzenergie w^2/(q-1) (abgeschnitten: exakt, Grenzwert)
for q in (2,3,4,5):
    for t in range(20):
        Uv=Fr(random.randint(-9,9),random.randint(1,5)); wv=Fr(random.randint(-9,9),random.randint(1,5))
        for D in range(1,12):
            pot=Uv-wv*sum(Fr(1,q**d) for d in range(1,D+1))     # Potential D Ebenen unter v (Drop = Fluss)
            ck(abs(pot-(Uv-wv/(q-1)))<=abs(wv)/((q-1)*q**D),"Spurwert U(v)-w/(q-1) mit Rate q^-D/(q-1)")
            E=sum(q**d*(wv/q**d)**2 for d in range(1,D+1))
            ck(E<=wv*wv/(q-1) and wv*wv/(q-1)-E==wv*wv/((q-1)*q**D),"Schwanzenergie")
print("PASS review83:",n)
