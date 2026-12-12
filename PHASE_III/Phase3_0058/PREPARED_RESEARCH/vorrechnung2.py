# FR-ARI-007 Vorrechnung 2 (Claude), exakt. Unabhaengige Pruefung von ChatGPTs A1/A3 und neue Modellfrage Z3.
from fractions import Fraction as Q
import itertools, random
rng = random.Random(77); n_ok = 0
def ok(c, m=''):
    global n_ok
    assert c, m; n_ok += 1
def solve(A, b):
    n = len(A); M = [A[i][:] + [b[i]] for i in range(n)]
    for c in range(n):
        p = next(r for r in range(c, n) if M[r][c] != 0); M[c], M[p] = M[p], M[c]
        pv = M[c][c]; M[c] = [x/pv for x in M[c]]
        for r in range(n):
            if r != c and M[r][c] != 0:
                f = M[r][c]; M[r] = [x - f*y for x, y in zip(M[r], M[c])]
    return [M[i][n] for i in range(n)]
def energy(edges, val):  # Einheitskanten, ohne Faktor 1/2
    return sum((val[u] - val[v])**2 for u, v in edges)
def reduce_tree(levels, leafvals):
    """Baum mit Ebenenaritaeten levels, Wurzel auf 0, Blaetter fest, innere Knoten minimieren (harmonisch)."""
    nodes = [()]; edges = []; layer = [()]
    for q in levels:
        new = []
        for v in layer:
            for c in range(q): w = v + (c,); nodes.append(w); edges.append((v, w)); new.append(w)
        layer = new
    leaves = layer; inner = [v for v in nodes if v != () and v not in set(leaves)]
    idx = {v: i for i, v in enumerate(inner)}
    A = [[Q(0)]*len(inner) for _ in inner]; b = [Q(0)]*len(inner)
    fixed = {(): Q(0)}; fixed.update(dict(zip(leaves, leafvals)))
    for u, v in edges:
        for x, y in ((u, v), (v, u)):
            if x in idx:
                A[idx[x]][idx[x]] += 1
                if y in idx: A[idx[x]][idx[y]] -= 1
                else: b[idx[x]] += fixed[y]
    sol = solve(A, b) if inner else []
    val = dict(fixed); val.update({v: sol[idx[v]] for v in inner})
    return energy(edges, val), leaves
# A1 (ChatGPT): binaer, zwei Ebenen
E1, _ = reduce_tree([2, 2], [Q(1), Q(-1), Q(0), Q(0)]); E2, _ = reduce_tree([2, 2], [Q(1), Q(0), Q(-1), Q(0)])
ok(E1 == 2 and E2 == Q(4, 3))
# allgemeine Formel fuer q-aer, zwei Ebenen: E = sum x^2 - sum_g (sum_g x)^2/(q+1)
for q in (2, 3, 4):
    for _ in range(30):
        x = [Q(rng.randint(-5, 5)) for _ in range(q*q)]
        E, _ = reduce_tree([q, q], x)
        ok(E == sum(t*t for t in x) - sum(sum(x[g*q:(g+1)*q])**2 for g in range(q))/(q + 1))
# Stern mit Leitwert g: E = g sum x^2 -> fuer (1,-1,0,0) und (1,0,-1,0) gleich: kein Skalar passt
ok(2*1 == 2*1 and E1 != E2)
# Radialer Widerstand q1 x q2 (Wurzel 1, Blaetter 0): R = 1/q1 + 1/(q1 q2)
for q1, q2 in ((2, 3), (3, 2), (2, 5), (5, 2)):
    R = Q(1, q1) + Q(1, q1*q2); ok((q1, q2) != (2, 3) or R == Q(2, 3)); ok((q1, q2) != (3, 2) or R == Q(1, 2))
# A3: Abstand im Worbaum (gemeinsames Praefix), Leitwert = 1/Abstand (G186)
def dist(u, v):
    k = 0
    while k < min(len(u), len(v)) and u[k] == v[k]: k += 1
    return (len(u) - k) + (len(v) - k)
ok(dist('aa', 'ab') == 2 and dist('aa', 'ba') == 4)
# Z3 (neu, Modell): Spektralzeta bei ebenenweiser Aritaet (q_1, q_2, ...), verallgemeinert aus G444/G690:
#   Ebene n: Eigenwert lambda_n = (q_{n+1}-1) N_n, Vielfachheit (q_{n+1}-1) N_n, N_n = q_1...q_n
#   (fuer konstantes q exakt Bestand: (q-1) q^n, G444/G690). zeta(s) = sum_n lambda_n^(1-s)
def zeta_seq(seq, s, L):
    N, z = 1, Q(0)
    for n in range(L):
        q = seq(n); lam = (q - 1)*N; z += Q(1, lam**(s - 1)); N *= q
    return z
for q in (2, 3, 5):
    for s in (2, 3):
        ok(abs(zeta_seq(lambda n: q, s, 80) - Q(1, (q - 1)**(s - 1))/(1 - Q(q, q**s))) < Q(1, 10**20))
res = {}
for (a, b) in ((2, 3), (3, 2)):
    for s in (2, 3):
        z = zeta_seq(lambda n: a if n % 2 == 0 else b, s, 120)
        # geschlossene Form: (( (a-1)^(1-s) + ((b-1)a)^(1-s) ) / (1 - (ab)^(1-s))
        closed = (Q(1, (a - 1)**(s - 1)) + Q(1, ((b - 1)*a)**(s - 1)))/(1 - Q(1, (a*b)**(s - 1)))
        ok(abs(z - closed) < Q(1, 10**20)); res[(a, b, s)] = closed
for s in (2, 3):
    ok(res[(2, 3, s)] != res[(3, 2, s)])                                  # reihenfolgeabhaengig
    prod = (Q(1, 1)/(1 - Q(2, 2**s)))*(Q(1, 2**(s - 1))/(1 - Q(3, 3**s)))  # zeta_2 * zeta_3 (Bestandsform)
    if s == 2: ok(res[(2, 3, s)] == prod == Q(3, 2) and res[(3, 2, s)] != prod)  # Zufallstreffer bei s=2 (nur (2,3))
    else: ok(res[(2, 3, s)] != prod and res[(3, 2, s)] != prod)             # kein Produkt der lokalen Faktoren
print("Z3 s=2: (2,3) ->", res[(2, 3, 2)], float(res[(2, 3, 2)]), "| (3,2) ->", res[(3, 2, 2)], float(res[(3, 2, 2)]),
      "| Nenner-Faktor (1-6^(1-s))^-1 in beiden")
# Z4: Produkttraeger (Paare von Strahlen) mit Tensoroperator: Eigenwerte multiplizieren -> zeta faktorisiert
for s in (2, 3):
    z2 = [((2 - 1)*2**n, (2 - 1)*2**n) for n in range(25)]; z3 = [((3 - 1)*3**n, (3 - 1)*3**n) for n in range(18)]
    zt = sum(m1*m2*Q(1, (l1*l2)**s) for l1, m1 in z2 for l2, m2 in z3)
    ok(zt == sum(m*Q(1, l**s) for l, m in z2)*sum(m*Q(1, l**s) for l, m in z3))
# Zufall bei s=2 algebraisch: x=2^(1-s), y=3^(1-s): (1+x^2)/(1-xy) = x/((1-x)(1-y)) <=> (1+x^2)(1-x)(1-y) = x(1-xy)
hits = [s for s in range(2, 40) if (1 + Q(1, 4**(s-1)))*(1 - Q(1, 2**(s-1)))*(1 - Q(1, 3**(s-1))) == Q(1, 2**(s-1))*(1 - Q(1, 6**(s-1)))]
ok(hits == [2]); print("Gleichheit (2,3)-Zeta = zeta_2*zeta_3 fuer natuerliche s in [2,40) nur bei s =", hits)
print(f"PASS {n_ok} exakte Assertions")
