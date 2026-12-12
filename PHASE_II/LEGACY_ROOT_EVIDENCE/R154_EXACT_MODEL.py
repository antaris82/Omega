from fractions import Fraction as Q
from itertools import product

checks = 0
def check(p):
    global checks
    assert p
    checks += 1

def model(q, d, support):
    levels = [list(product(range(q), repeat=h)) for h in range(d+1)]
    U = {(): Q(0)}
    for layer in levels[1:]:
        for w in layer:
            U[w] = U[w[:-1]] + support.get(w,Q(0))
    # Eliminate the infinite homogeneous continuation under depth d:
    # each leaf has conductance q-1 to its constant limiting value.
    C = {w: Q(q-1) for w in levels[-1]}
    P = {w: U[w] for w in levels[-1]}
    for layer in reversed(levels[:-1]):
        for w in layer:
            kids = [w+(i,) for i in range(q)]
            weights = [C[t]/(1+C[t]) for t in kids]
            C[w] = sum(weights,Q(0))
            P[w] = sum((c*P[t] for c,t in zip(weights,kids)),Q(0))/C[w]
    W = {(): P[()]}
    for layer in levels[1:]:
        for w in layer:
            W[w] = (W[w[:-1]]+C[w]*P[w])/(1+C[w])
    EU = sum((v*v for v in support.values()),Q(0))
    tail = (q-1)*sum(((W[w]-U[w])**2 for w in levels[-1]),Q(0))
    EW = sum(((W[w]-W[w[:-1]])**2 for layer in levels[1:] for w in layer),Q(0))+tail
    D = {w: U[w]-W[w] for w in U}
    ER = sum(((D[w]-D[w[:-1]])**2 for layer in levels[1:] for w in layer),Q(0))+tail
    check(EU == EW+ER)
    check(0<=EW<=EU and ER>=0)
    for layer in levels[:-1]:
        for w in layer:
            check(sum((W[w+(i,)]-W[w] for i in range(q)),Q(0)) + (W[w[:-1]]-W[w] if w else 0)==0)
    for w in levels[-1]:
        check(W[w[:-1]]-W[w]+(q-1)*(U[w]-W[w])==0)
    return EU,EW,ER

cases = [{(0,): Q(1)}, {(0,):Q(1,2),(1,):Q(-2,3)}, {(0,0):Q(1), (1,):Q(-1,2)}]
for support in cases:
    depth = max(map(len,support))
    results = []
    for q in range(2,26):
        M,E,R = model(q,depth,support)
        results.append((q,M,E,R))
        if support == cases[0]:
            check(R==Q(2,q)-Q(1,q*q))
    for k in range(1,4):
        eps=Q(1,2**k)
        hits=[i for i,(_,M,E,R) in enumerate(results) if M<=E+eps]
        check(bool(hits))
        i=hits[0]
        check(results[i][3]<=eps)
        check(all(M>E+eps for _,M,E,R in results[:i]))
# Uniform energy-budget arithmetic of the two approximations and Cauchy modulus.
for k in range(12):
    eps=Q(1,2**k)
    small=Q(1,2**(k+2))
    check(4*small==eps)
    for i in range(-9,10):
        for j in range(-9,10):
            a,b=Q(i,16),Q(j,16)
            check((a+b)**2<=2*a*a+2*b*b)
            check(a*a==(-a)*(-a))
            if a*a<=small and b*b<=small:
                check((a+b)**2<=eps)
print(f'PASS R154 exact rational model: {checks} checks; finite supports, eliminated descendant conductance, first-hit energy test, dyadic budgets.')
