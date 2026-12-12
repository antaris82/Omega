#!/usr/bin/env python3
from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random

rng = Random(3096)
counts = Counter()

def check(group, condition):
    if not condition:
        raise AssertionError(group)
    counts[group] += 1

def words(q,n):
    return list(product(range(q), repeat=n))

def prefix(a,b):
    i = 0
    for x,y in zip(a,b):
        if x != y:
            break
        i += 1
    return i

def full(q,a,b):
    return (q-1)*len(a) if a == b else (q-1)*prefix(a,b)-1

def cut(q,L):
    I, F = set(), {()}
    for n in range(L):
        for u in sorted(v for v in F if len(v)==n):
            if rng.randrange(3):
                I.add(u); F.remove(u); F.update(u+(i,) for i in range(q))
    return I, F

def pair(q,n,A,B):
    return Q(sum(x*y for x,y in zip(A,B)), q**(2*n))

for q in range(2,5):
    for L in range(1,4):
        for rep in range(4):
            I,F = cut(q,L)
            masks = []
            for n in range(L):
                masks.append({u:rng.randrange(-2,3) for u in words(q,n)})
            K = [rng.randrange(-3,4)]
            budget = pair(q,0,K,K)
            for n in range(L):
                W = words(q,n+1); P = words(q,n); pos={w:i for i,w in enumerate(P)}
                lift=[K[pos[a[:-1]]*len(P)+pos[b[:-1]]] for a in W for b in W]
                J=[masks[n][a[:-1]]*(q*(a[-1]==b[-1])-1) if a[:-1]==b[:-1] else 0 for a in W for b in W]
                check('lift_isometry',pair(q,n+1,lift,lift)==pair(q,n,K,K))
                check('actual_mask_cross',pair(q,n+1,lift,J)==0)
                K=[a+b for a,b in zip(lift,J)]; budget+=pair(q,n+1,J,J)
                check('schedule_budget',pair(q,n+1,K,K)==budget)
            W=words(q,L)
            leaf={w:next(u for u in F if w[:len(u)]==u) for w in W}
            residual=[full(q,a,b)-full(q,leaf[a],leaf[b]) for a in W for b in W]
            # Independently sum omitted G695 increments along the actual common prefix.
            omitted=[sum((q*(a[n]==b[n])-1) for n in range(L)
                         if a[:n]==b[:n] and a[:n] not in I) for a in W for b in W]
            check('adaptive_residual_entries',residual==omitted)
            check('adaptive_residual_mass',pair(q,L,residual,residual)==q*(sum(Q(1,q**(2*len(u))) for u in F)-Q(1,q**L)))

def M(k,r,z):
    x,p=z; den=1+k*k*r
    return ((1-k*k*r)*x/den+2*k*p/den,(1-k*k*r)*p/den-2*k*r*x/den)

def E(r,z):
    x,p=z;return p*p+r*x*x

def sub(a,b):return tuple(x-y for x,y in zip(a,b))

def power(k,r,z,n):
    for _ in range(n):z=M(k,r,z)
    return z

def coef(a):return ((1-a*a)/(1+a*a),2*a/(1+a*a))

for _ in range(150):
    k,l,r,s=(Q(rng.randrange(-6,7),rng.randrange(1,6)) for _ in range(4))
    if not s:s=Q(1)
    x,p=(Q(rng.randrange(-8,9),rng.randrange(1,6)) for _ in range(2))
    u,v=k*r,l*s; A,B=coef(u); C,D=coef(v)
    # The normalized shell chart uses the actual transported coordinate pattern (p-r*x,p+r*x).
    # Arbitrary nonzero common scale cancels from the coefficient gap identity.
    a,b=p-r*x,p+r*x
    actual=(A*a-B*b-(C*a-D*b),B*a+A*b-(D*a+C*b))
    check('transport_scaled_gap',(1+u*u)*(1+v*v)*sum(t*t for t in actual)==4*(u-v)**2*(a*a+b*b))
    check('transport_chart',r*M(k,r*r,(x,p))[0]==B*p+A*(r*x))

for q in range(2,6):
    for L in range(1,4):
        for rep in range(5):
            Z={(): (Q(rng.randrange(-3,4)),Q(rng.randrange(-3,4)))}
            for n in range(L):
                for u in words(q,n):
                    X=[Q(rng.randrange(-4,5),rng.randrange(1,4)) for i in range(q-1)]
                    P=[Q(rng.randrange(-4,5),rng.randrange(1,4)) for i in range(q-1)]
                    X.append(-sum(X));P.append(-sum(P))
                    Z.update({u+(i,):(X[i],P[i]) for i in range(q)})
            rate=lambda w:Q((q-1)*q**(len(w)-1)) if w else Q(0)
            weight=lambda w:Q(1,q**len(w))
            k=Q(rng.randrange(1,4),rng.randrange(3,9))
            step={w:M(k,rate(w),z) if w else z for w,z in Z.items()}
            check('core_energy_sum',sum(weight(w)*E(rate(w),z) for w,z in step.items())==sum(weight(w)*E(rate(w),z) for w,z in Z.items()))
            for n in range(L):
                for u in words(q,n):
                    check('core_balance',all(sum(step[u+(i,)][j] for i in range(q))==0 for j in (0,1)))
            check('core_constant',step[()]==Z[()])
            m,j=2,2; fine={w:power(k/2**j,rate(w),z,m*2**j) if w else z for w,z in Z.items()}
            coarse={w:power(k,rate(w),z,m) if w else z for w,z in Z.items()}
            N=rng.randrange(L+1)
            retain=lambda w:len(w)<=N
            err=sum(weight(w)*E(rate(w),sub(fine[w],coarse[w] if retain(w) else (Q(0),Q(0)))) for w in Z)
            tail=sum(weight(w)*E(rate(w),Z[w]) for w in Z if not retain(w))
            terr=sum(weight(w)*E(rate(w),sub(fine[w],coarse[w])) for w in Z if retain(w))
            factor=Q(4*m*m,9)*k**6*(1-Q(1,4**j))**2
            bound=factor*sum(weight(w)*rate(w)**3*E(rate(w),Z[w]) for w in Z if retain(w))
            check('space_time_exact',err==tail+terr)
            check('space_time_bound',terr<=bound)
            allerr=sum(weight(w)*E(rate(w),sub(fine[w],coarse[w])) for w in Z)
            check('two_full_evolutions_bound',allerr<=4*tail+bound)
            check('reversibility',all(M(-k,rate(w),step[w])==Z[w] for w in Z if w))

# Pivot contrasts are independent but not orthogonal: this rules out a diagonal-energy substitution.
v=(-1,1,0); w=(-1,0,1)
check('pivot_cross_nonzero',sum(a*b for a,b in zip(v,w))==1)
check('pivot_energy_not_diagonal',sum((a+b)**2 for a,b in zip(v,w))==6 and sum(a*a+b*b for a,b in zip(v,w))==4)
# A missing mass factor changes the fine pairing, even when both coarse arrays are constant.
check('lift_without_mass_false',sum([1]*9)==9 and pair(3,1,[1]*9,[1]*9)==1)
for name,count in sorted(counts.items()):print(f'{name}: {count} PASS')
print(f'TOTAL: {sum(counts.values())} PASS')
