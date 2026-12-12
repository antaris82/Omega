from fractions import Fraction as Q
from itertools import product
from functools import lru_cache

checks=0
def check(p):
    global checks
    assert p
    checks+=1

def coeff(q,seed,depth):
    a={}
    for j in range(depth):
        for u in product(range(q),repeat=j):
            vals=[Q((seed+sum((i+1)*c for i,c in enumerate(u))+3*c)%7-3,q**(j+1)) for c in range(q-1)]
            vals.append(-sum(vals))
            a[u]=tuple(vals)
    return Q(seed-2,3),a

def energy(q,a):
    return Q(q-1,q)*sum(x*x for v in a.values() for x in v)

def cut_energy(q,a,H):
    return Q(q-1,q)*sum(sum(x*x for x in v)*(1-Q(1,q**(H-len(u)))) for u,v in a.items() if len(u)<H)

def lift(q,c,a):
    @lru_cache(None)
    def U(v):
        return c+sum(a[u][v[len(u)]]*(1-Q(1,q**(len(v)-len(u)))) for u in a if len(u)<len(v) and v[:len(u)]==u)
    return U

def cut(q,U,H):
    return sum((U(u+(c,))-U(u))**2 for j in range(H) for u in product(range(q),repeat=j) for c in range(q))

def mean_sq(q,U,H):
    return Q(1,q**H)*sum(U(v)**2 for v in product(range(q),repeat=H))

for q in range(2,5):
    for depth in range(1,4):
        for seed in range(4):
            c,a=coeff(q,seed,depth)
            d,b=coeff(q,seed+1,depth)
            U,V=lift(q,c,a),lift(q,d,b)
            keys=a.keys()|b.keys()
            ab={u:tuple(x-y for x,y in zip(a.get(u,(0,)*q),b.get(u,(0,)*q))) for u in keys}
            W=lift(q,c-d,ab)
            E=energy(q,a); F=energy(q,ab)
            check(U(())==c)
            check(V(())==d)
            for H in range(depth+2):
                check(cut(q,U,H)==cut_energy(q,a,H))
                check(cut(q,U,H)<=E)
                check(cut(q,W,H)==cut_energy(q,ab,H))
                check(cut(q,W,H)<=F)
                check(mean_sq(q,W,H)<=2*(c-d)**2+Q(2,q-1)*F)
                for v in product(range(q),repeat=H):
                    check(U(v)-V(v)==W(v))
                    check((U(v[:-1]) if v else U(()))+sum(U(v+(c,)) for c in range(q))==(q+1)*U(v))
# Explicit binomial infinite sequence: every level has alternating coefficients ±2^-j.
q=2
for m in range(5):
    a={u:(Q(1,2**j),-Q(1,2**j)) for j in range(m) for u in product(range(2),repeat=j)}
    U=lift(q,Q(1,3),a)
    check(energy(q,a)==2*(1-Q(1,2**m)))
    for n in range(m,6):
        b={u:(Q(1,2**j),-Q(1,2**j)) for j in range(n) for u in product(range(2),repeat=j)}
        diff={u:v for u,v in b.items() if u not in a}
        W=lift(q,Q(0),diff);V=lift(q,Q(1,3),b)
        check(energy(q,diff)==2*(Q(1,2**m)-Q(1,2**n)))
        for H in range(6):
            check(cut(q,W,H)<=Q(2,2**m))
            check(mean_sq(q,W,H)<=Q(4,2**m))
            for v in product(range(2),repeat=H): check(V(v)-U(v)==W(v))
print(f'PASS R142 exact independent rational tree model: {checks} assertions.')
print('Finite model checks only; not Lean proofs or validation of quotient/limit construction.')
