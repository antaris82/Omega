"""Exact finite-model checks of the reuse bridges. Not a Lean implementation."""
from fractions import Fraction as Q
from itertools import product, combinations
import random

def solve(A, b):
    M = [[Q(x) for x in row] + [Q(v)] for row, v in zip(A, b)]
    n = len(M)
    for k in range(n):
        i = next(i for i in range(k, n) if M[i][k])
        M[k], M[i] = M[i], M[k]
        d = M[k][k]
        M[k] = [x/d for x in M[k]]
        for i in range(n):
            if i != k and M[i][k]:
                a = M[i][k]
                M[i] = [x-a*y for x,y in zip(M[i],M[k])]
    return [r[-1] for r in M]

rng = random.Random(8302)
counts = {"finite_root_shunt": 0, "oriented_mode_pair": 0, "frontier_trace": 0}
def check(k, ok):
    assert ok, k
    counts[k] += 1
for q in range(1,6):
    for depth in range(3):
        V = [w for k in range(depth+1) for w in product(range(q),repeat=k)]
        n=len(V); idx={v:i for i,v in enumerate(V)}
        H=[[Q(0) for _ in V] for _ in V]
        for v in V[1:]:
            i,j=idx[v],idx[v[:-1]]
            H[i][i]+=1; H[j][j]+=1; H[i][j]-=1; H[j][i]-=1
        for v in V:
            if len(v)==depth: H[idx[v]][idx[v]]+=q
        G=[row[:] for row in H]; G[0][0]+=1
        for i,v in enumerate(V):
            check("finite_root_shunt",G[i][i]==q+1)
        e0=[Q(1)]+[Q(0)]*(n-1)
        h=solve(H,e0)
        check("finite_root_shunt",h[0]>0)
        for _ in range(4):
            j=[Q(rng.randint(-9,9),rng.randint(1,4)) for v in V]
            u=solve(H,j)
            a=[v-u[0]*w/(1+h[0]) for v,w in zip(u,h)]
            check("finite_root_shunt",a==solve(G,j))
            check("finite_root_shunt",all(sum(g*x for g,x in zip(row,a))==b for row,b in zip(G,j)))
for t in range(2,7):
    subsets=[set(w) for k in range(t+1) for w in combinations(range(t),k)]
    s=Q(1,t)
    for A in subsets:
        f=[Q(i in A)-Q(len(A),t) for i in range(t)]
        amp=[-x for x in f]
        check("oriented_mode_pair",sum(amp)==0)
        # omegaEdgeDrop = parent - child; positive potential amplitude has negative drop
        check("oriented_mode_pair",all(-a*(1-s)==x*(1-s) for a,x in zip(amp,f)))
        for D in subsets:
            g=[Q(i in D)-Q(len(D),t) for i in range(t)]
            # exact geometric energy: each branch has sum (1-s)^2/(1-s)
            pair=(1-s)*sum(x*y for x,y in zip(f,g))
            check("oriented_mode_pair",pair==(1-s)*(len(A&D)-Q(len(A)*len(D),t)))
        # Every admissible balanced first-shell flow tests the sign.
        for _ in range(4):
            F=[Q(rng.randint(-5,5),3) for i in range(t-1)]
            F+=[-sum(F)]
            check("oriented_mode_pair",sum(x*y for x,y in zip(f,F))==sum(F[i] for i in A))
for q in range(2,6):
    for _ in range(20):
        U=Q(rng.randint(-9,9),3); w=Q(rng.randint(-9,9),4)
        boundary=U-w/(q-1)
        for m in range(1,7):
            actual=U-sum(w/Q(q)**j for j in range(1,m+1))
            pred=boundary+w/Q(q-1)/Q(q)**m
            check("frontier_trace",actual==pred)
            check("frontier_trace", (w*w/Q(q-1))*(1-Q(1,q)**m)==sum(w*w/Q(q)**j for j in range(1,m+1)))
print("PASS", counts, "total",sum(counts.values()))
