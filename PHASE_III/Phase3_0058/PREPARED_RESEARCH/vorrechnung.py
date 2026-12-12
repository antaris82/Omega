# Vorrechnung zum Faden "Multiplikative Ausschnittstruktur" (Claude), exakt, Modell auf Basis der Bestandsdefinitionen
# omegaRationalLayerResistance beta n = beta*(1+R_{n-1}) (G215), Fixpunkt F(beta) = beta/(1-beta) (G218),
# omegaNoteDecay a k = (1/(a+1))^k = beta^k mit beta = 1/q (G255/G260).
from fractions import Fraction as Q
n_ok = 0
def ok(c, m=''):
    global n_ok
    assert c, m; n_ok += 1
def R(beta, n):
    v = Q(0)
    for _ in range(n): v = beta*(1 + v)
    return v
F = lambda beta: beta/(1 - beta)
print("q | beta=1/q | Fixpunkt F | 1+F = (1-1/q)^-1")
for q in [2, 3, 4, 5, 6, 7, 8, 9]:
    b = Q(1, q); print(q, b, F(b), 1 + F(b))
    ok(1 + F(b) == 1/(1 - b))                                        # lokaler Faktor bei s=1
    for k in range(1, 12):
        ok(R(b, 2*k) == (1 + b)/b*R(b*b, k))                         # Buendelung zweier Ebenen: exakte Renormierung
        ok(R(b, 3*k) == (1 + b + b*b)/(b*b)*R(b**3, k))              # drei Ebenen
    ok(1/(1 - b) == (1 + b)*(1/(1 - b*b)))                           # (1-q^-1)^-1 = (1+q^-1)(1-q^-2)^-1
# abwechselnde Ebenen (q1,q2): Schichtfaktoren b1,b2,b1,b2,...  -> 1 + Fixpunkt
def alt(b1, b2, n=400):
    v, w, out = Q(1), Q(1), Q(1)
    for k in range(n):
        w *= (b1 if k % 2 == 0 else b2); out += w
    return out
for q1, q2 in [(2, 3), (2, 5), (3, 4)]:
    b1, b2 = Q(1, q1), Q(1, q2); closed = (1 + b1)/(1 - b1*b2)
    ok(abs(alt(b1, b2) - closed) < Q(1, 10**30))
    prod = (1/(1 - b1))*(1/(1 - b2))
    print(f"abwechselnd ({q1},{q2}): 1+F = {closed} ; Produkt der Faktoren = {prod} ; gleich? {closed == prod}")
    ok(closed != prod)
# freies Monoid (Woerter) vs. freies kommutatives Monoid (Multimengen) ueber Alphabet {2,3}, Gewicht n^-s, s=2
s = 2
w2, w3 = Q(1, 2**s), Q(1, 3**s)
words = 1/(1 - w2 - w3)                                               # Summe ueber alle Woerter: geometrisch
multisets = (1/(1 - w2))*(1/(1 - w3))                                 # Summe ueber 2^a 3^b: Euler-Teilprodukt
direct = sum(Q(1, (2**a*3**b)**s) for a in range(60) for b in range(40))
ok(abs(multisets - direct) < Q(1, 10**20))
print(f"s=2, Alphabet {{2,3}}: Woerter 1/(1-2^-2-3^-2) = {words} = {float(words):.6f}; "
      f"Multimengen (1-2^-2)^-1(1-3^-2)^-1 = {multisets} = {float(multisets):.6f}")
ok(words != multisets)
print(f"PASS {n_ok} exakte Assertions")
# V6: Spektralzeta des Haar-Energieoperators im Bestand (G444 omegaHaarEnergyRate q n = (q-1) q^n,
# G690 r181HaarMultiplicity: kumulativ q^N - 1, also Vielfachheit (q-1) q^n auf Ebene n)
# zeta_q(s) = sum_n (q-1) q^n ((q-1) q^n)^(-s) = (q-1)^(1-s) (1 - q^(1-s))^(-1)  (s > 1)
for q in (2, 3, 5, 7):
    for s in (2, 3, 4):
        lhs = sum((q - 1)*q**n*Q(1, ((q - 1)*q**n)**s) for n in range(90))
        rhs = Q(1, (q - 1)**(s - 1))/(1 - Q(q, q**s))
        ok(abs(lhs - rhs) < Q(1, 10**20))
        # Zustandssumme V5 hat denselben lokalen Faktor: (1 - q^(1-s))^(-1)
        ok(rhs*(q - 1)**(s - 1) == 1/(1 - Q(q, q**s)))
# Tensorprodukt: Eigenwerte multiplizieren sich -> Spektralzeta faktorisiert (endlicher Abschnitt, exakt)
A = [(Q(2*2**n), 2**n) for n in range(6)]; B = [(Q(2*3**n), 2*3**n) for n in range(5)]
for s in (2, 3):
    zA = sum(m*Q(1, l**s) for l, m in A); zB = sum(m*Q(1, l**s) for l, m in B)
    zAB = sum(ma*mb*Q(1, (la*lb)**s) for la, ma in A for lb, mb in B)
    zSum = sum(ma*mb*Q(1, (la + lb)**s) for la, ma in A for lb, mb in B)
    ok(zAB == zA*zB and zSum != zA*zB)
print(f"PASS {n_ok} exakte Assertions (inkl. V6)")
