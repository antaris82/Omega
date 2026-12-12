from fractions import Fraction as Q
from itertools import product

checks = 0
def check(ok):
    global checks
    assert ok
    checks += 1

def words(q,n):
    return list(product(range(q),repeat=n))

def synth(q, coeff, n):
    return {w:sum((coeff.get(w[:j],Q(0)) for j in range(n+1)),Q(0)) for w in words(q,n)}

def analyze(q, f, n):
    levels = [f]
    for d in range(n-1,-1,-1):
        levels.append({w:sum((levels[-1][w+(c,)] for c in range(q)),Q(0))/q for w in words(q,d)})
    levels.reverse()
    out = {():levels[0][()]}
    for d in range(1,n+1):
        out.update({w:levels[d][w]-levels[d-1][w[:-1]] for w in words(q,d)})
    return out

def drop(q, root, a, parent, c):
    if parent[:len(root)] != root or len(parent)<len(root):
        return Q(0)
    d = len(parent)-len(root)
    branch = c if d==0 else parent[len(root)]
    return a[branch]*(q-1)*Q(1,q**(d+1))

for q in (2,3,4):
    for n in range(5):
        for seed in range(7):
            f = {w:Q((sum((i+1)*(c+1) for i,c in enumerate(w))+seed*3)%17-8,seed+1) for w in words(q,n)}
            a = analyze(q,f,n)
            check(synth(q,a,n)==f)
            for d in range(n):
                for w in words(q,d):
                    check(sum(a[w+(c,)] for c in range(q))==0)
            fl={w+(c,):val for w,val in f.items() for c in range(q)}
            al=analyze(q,fl,n+1)
            check(all(al[w]==v for w,v in a.items()))
            check(all(al[w]==0 for w in words(q,n+1)))
            check(sum(Q(1,q**len(w))*v*v for w,v in a.items())==sum(v*v for v in f.values())/q**n)
    roots = [(),(0,),(1,),(0,0),(0,1),(1,0)]
    for H in range(2,6):
        for seed in range(5):
            amps=[]
            for i in range(len(roots)):
                a=[Q((j+1)*(i+1)-seed,seed+2) for j in range(q-1)]
                a.append(-sum(a)); amps.append(a)
            edges=[(w,c) for j in range(H) for w in words(q,j) for c in range(q)]
            ds=[[drop(q,r,a,w,c) for w,c in edges] for r,a in zip(roots,amps)]
            for i,r in enumerate(roots):
                check(sum(v*v for v in ds[i])==Q(q-1,q)*(1-Q(1,q**(H-len(r))))*sum(v*v for v in amps[i]))
                for j in range(i):
                    check(sum(x*y for x,y in zip(ds[i],ds[j]))==0)
            check(sum(sum(xs)**2 for xs in zip(*ds))==sum(sum(x*x for x in d) for d in ds))
    # An individual edge in a nested overlap need not have zero cross term.
    a=[Q(1),Q(-1)]+[Q(0)]*(q-2)
    check(drop(q,(),a,(0,),0)*drop(q,(0,),a,(0,),0)!=0)
for k in range(12):
    N=2**k
    p=[Q(1)-Q(j,N) for j in range(N+1)]
    check((1-p[0])**2+sum((p[j]-p[j+1])**2 for j in range(N))==Q(1,N))
print(f'PASS R134: {checks} exact rational model assertions; chronological word convention; finite selected regular models, not Lean proofs.')
