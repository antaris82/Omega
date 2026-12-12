from fractions import Fraction as Q
from random import Random
from itertools import product
rng = Random(150)
checks = 0

def check(ok):
    global checks
    assert ok
    checks += 1

def words(q,h):
    return list(product(range(q),repeat=h))

def solve(q,H,values):
    # Independent finite Dirichlet solver: equivalent conductance and
    # mean of descendants, followed by back substitution.
    mean = dict(values)
    conductance = {1: Q(q)}
    for h in range(2,H+1):
        c = conductance[h-1]
        conductance[h] = q*c/(1+c)
    for h in range(H-1,-1,-1):
        for w in words(q,h):
            mean[w] = sum((mean[w+(i,)] for i in range(q)),Q(0))/q
    U = {():mean[()]}
    for h in range(1,H):
        c = conductance[H-h]
        for w in words(q,h):
            U[w] = (U[w[:-1]]+c*mean[w])/(1+c)
    U.update(values)
    return U

def extend(U,q,w):
    for j,c in enumerate(w):
        if c>=q:
            return U[w[:j]]
    return U[w]

def energy(U,K,H):
    return sum(((U[w]-U[w[:-1]])**2 for h in range(1,H+1) for w in words(K,h)),Q(0))

def kirchhoff(U,K,H):
    for h in range(H):
        for w in words(K,h):
            incoming = U[w[:-1]]-U[w] if w else Q(0)
            check(incoming == sum((U[w]-U[w+(i,)] for i in range(K)),Q(0)))

strict_down = 0
for q,r,H in product(range(2,5),range(2,5),range(1,5)):
    K=max(q,r)
    allnodes=[w for h in range(H+1) for w in words(K,h)]
    for trial in range(4):
        # Include constants, arbitrary rational boundary data, and
        # a mode confined to two source first-child cylinders.
        if trial==0:
            f={w:Q(5,7) for w in words(q,H)}
        elif trial==1:
            f={w:Q(1 if w[0]==0 else -1 if w[0]==q-1 else 0) for w in words(q,H)}
        else:
            f={w:Q(rng.randrange(-9,10),rng.randrange(1,9)) for w in words(q,H)}
        A=solve(q,H,f)
        kirchhoff(A,q,H)
        U={w:extend(A,q,w) for w in allnodes}
        g={w:U[w] for w in words(r,H)}
        B=solve(r,H,g)
        kirchhoff(B,r,H)
        W={w:extend(B,r,w) for w in allnodes}
        V={w:U[w]-W[w] for w in allnodes}
        EU,EW,EV=(energy(P,K,H) for P in (U,W,V))
        check(EU==EW+EV)
        check(EW<=EU)
        check((EW==EU)==(U==W))
        if q<=r:
            kirchhoff(U,r,H)
            check(U==W)
            check(EU==EW)
            check(all(U[w]==W[w] for w in words(q,H)))
            Aback=solve(q,H,{w:W[w] for w in words(q,H)})
            check(Aback==A)
        if r<q and trial==1:
            check(EW<EU)
            strict_down+=1
        if trial==0:
            check(EU==EW==EV==0)
        for w in allnodes:
            if w and w[-1]>=q:
                check(U[w]==U[w[:-1]])
        # Rational names produced from one common rational node sequence;
        # here deliberately independently perturbed sequences for the model.
        def a(n,w):
            return U[w]+Q((len(w)+sum(w)+1)%5-2,2**(n+3))
        for w in allnodes[:min(20,len(allnodes))]:
            for n in range(4):
                check(abs(a(n,w)-U[w])<=Q(1,2**(n+1)))
                if w:
                    check(abs((a(n,w)-a(n,w[:-1]))-(U[w]-U[w[:-1]]))<=Q(1,2**(n+1)))
check(strict_down>0)
print(f'PASS R150: {checks} exact rational model checks; {strict_down} strict down-transfer examples.')
print('Finite Dirichlet models only; no verification of quotient elimination, Lean elaboration or universal infinite statements.')
