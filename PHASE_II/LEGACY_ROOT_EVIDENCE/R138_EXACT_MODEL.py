from fractions import Fraction as F
from itertools import product
from random import Random

# Algebraic finite coefficient checks; independent of Lean and of the Omega DtN implementation.
rng=Random(138)
checks=0
def check(test):
    global checks
    assert test
    checks+=1

def words(q,H): return [w for n in range(H+1) for w in product(range(q),repeat=n)]
def rate(q,w): return 0 if not w else (q-1)*q**(len(w)-1)
def pair(q,x,y): return sum((F(1,q**len(w))*x[w]*y[w] for w in x),F(0))
def op(q,x): return {w:rate(q,w)*a for w,a in x.items()}
def resolvent(q,x): return {w:a/F(1+rate(q,w)) for w,a in x.items()}
def cut(x,H): return {w:a if len(w)<=H else F(0) for w,a in x.items()}
def add(x,y): return {w:a+y[w] for w,a in x.items()}
def sub(x,y): return {w:a-y[w] for w,a in x.items()}
def shift(q,x): return add(x,op(q,x))
def form(q,x,y): return pair(q,shift(q,x),y)
def balanced(q,H):
    x={():F(rng.randint(-7,7),rng.randint(1,7))}
    for n in range(H):
        for w in product(range(q),repeat=n):
            vals=[F(rng.randint(-7,7),rng.randint(1,7)) for c in range(q-1)]
            vals.append(-sum(vals,F(0)))
            x.update({w+(c,):v for c,v in enumerate(vals)})
    return x

for q in range(2,6):
    for H in range(5):
        for _ in range(5):
            x,y,z=(balanced(q,H) for _ in range(3))
            u=op(q,x)
            t=add(x,u)
            r=resolvent(q,t)
            s=op(q,r)
            check(r==x)
            check(add(r,s)==t)
            check(pair(q,u,y)==pair(q,x,op(q,y)))
            check(pair(q,u,x)>=0)
            check(form(q,x,y)==pair(q,t,y))
            check(form(q,x,x)>=0)
            check(pair(q,sub(resolvent(q,x),resolvent(q,y)),sub(resolvent(q,x),resolvent(q,y)))<=pair(q,sub(x,y),sub(x,y)))
            # Weak tests separate a perturbed graph from the exact graph, including in the constant mode.
            bad=add(u,z)
            defect=pair(q,bad,z)-pair(q,x,op(q,z))
            check(defect==pair(q,z,z))
            check((defect==0)==all(a==0 for a in z.values()))
            for h in range(H+1):
                check(op(q,cut(x,h))==cut(u,h))
                check(pair(q,cut(u,h),cut(u,h))<=pair(q,u,u))
                check(pair(q,cut(x,h),cut(x,h))<=pair(q,x,x))
                check(form(q,cut(x,h),cut(x,h))<=form(q,x,x))

# Exact finite partial sums of the proposed infinite counterexamples.
# These do not prove that the corresponding Lean completion classes exist.
for q in range(2,8):
    for N in range(1,21):
        b=[F(2,q)*F(1,q**(4*n)) for n in range(N)]
        e=[F(2*(q-1),q)*F(1,q**(2*n)) for n in range(N)]
        d=[F(2*(q-1)**2,q) for n in range(N)]
        for n in range(N):
            lam=(q-1)*q**(2*n)
            check(lam*b[n]==e[n])
            check(lam*e[n]==d[n])
        check(sum(d,F(0))==N*F(2*(q-1)**2,q))
        check(sum(b,F(0))<F(2,q)/(1-F(1,q**4)))
        check(sum(e,F(0))<F(2*(q-1),q)/(1-F(1,q**2)))
print(f'PASS R138: {checks} exact finite coefficient and partial-sum assertions; no Lean kernel or Omega leaf-value DtN test.')
