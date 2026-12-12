"""Independent rational circuit, PB choice kernel, and finite-sector checks."""
from fractions import Fraction as F
from itertools import product
from collections import defaultdict
from math import comb
import random

counts=defaultdict(int)
def check(x, category):
    assert x,category
    counts[category]+=1

def mat(n, f): return [[F(f(i,j)) for j in range(n)] for i in range(n)]
def mm(a,b): return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*b)] for row in a]
def tr(a): return list(map(list,zip(*a)))
def add(a,b): return [[x+y for x,y in zip(r,s)] for r,s in zip(a,b)]
def sm(c,a): return [[c*x for x in r] for r in a]
def pref(a,b):
    k=0
    for x,y in zip(a,b):
        if x!=y: break
        k+=1
    return k

def laplacian(K):
    return [[-v if i!=j else sum((x for k,x in enumerate(row) if k!=i),F(0)) for j,v in enumerate(row)] for i,row in enumerate(K)]

def primitive_response(q,N,words,ground_tail=True):
    # All edges unit conductance. Exact constant-descendant terminal impedance:
    # R=(1+R)/q, hence g=q-1; attach one terminal per depth-N node.
    adj=defaultdict(dict)
    def connect(a,b,g):
        adj[a][b]=adj[a].get(b,F(0))+g
        adj[b][a]=adj[b].get(a,F(0))+g
    inner=[w for n in range(N+1) for w in product(range(q),repeat=n)]
    for w in inner:
        if w: connect(w,w[:-1],F(1))
    for w in words: connect(w,('terminal',)+w,F(q-1))
    for v in reversed(inner):
        nbr=list(adj[v].items()); tot=sum((g for _,g in nbr),F(0))
        assert tot>0
        for i,(a,g) in enumerate(nbr):
            for b,h in nbr[i+1:]: connect(a,b,g*h/tot)
        for a,_ in nbr: del adj[a][v]
        del adj[v]
    return laplacian([[adj[('terminal',)+a].get(('terminal',)+b,F(0)) for b in words] for a in words])

def projections(q,N,words):
    M=q**N
    return [mat(M,lambda i,j: F(q**k,M) if words[i][:k]==words[j][:k] else 0) for k in range(N+1)]

for q in range(2,11):
    for N in range(0,17):
        r=[(q-1)*q**k for k in range(N)]
        m=[q**k*(q-1) for k in range(N)]
        check(sum(m)==q**N-1,'spectral_counts')
        check(sum((F(x,y) for x,y in zip(m,r)),F(0))==N,'zeta_one')
        check(sum((F(x,y*y) for x,y in zip(m,r)),F(0))==F(q,(q-1)**2)*(1-F(1,q**N)),'zeta_two')
        for k in range(N):
            pb=2*sum(q**j for j in range(k))+F(2*q,q-1)*q**k
            check(pb==F(2*(q+1),(q-1)**2)*r[k]-F(2,q-1),'rate_affine')
            K=r[k]*q**k-sum(r[j]*(q**(j+1)-q**j) for j in range(k))
            check(K==F(q-1,q+1)*(q*q**(2*k)+1),'kernel_closed')
            check(F(2*(q+1),(q-1)**2)*K-F(2,q-1)==F(2*q,q-1)*q**(2*k),'kernel_affine')

for q,N in [(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(5,2),(6,2)]:
    words=list(product(range(q),repeat=N)); M=len(words)
    E=projections(q,N,words)
    D=[add(E[k+1],sm(-1,E[k])) for k in range(N)]
    L=mat(M,lambda i,j:0)
    for k,A in enumerate(D):
        L=add(L,sm((q-1)*q**k,A))
        check(sum(A[i][i] for i in range(M))==(q-1)*q**k,'independent_projector_trace')
    S=primitive_response(q,N,words)
    # PB form from independently enumerated ordered choices at the branching cylinder.
    # Denominator sum over q(q-1) distinct ordered children of mass q^(-k-1).
    J=mat(M,lambda i,j:0 if i==j else 2*F(1,M)/(q*(q-1)*F(1,q**(2*(pref(words[i],words[j])+1)))))
    PB=laplacian(J)
    affine=add(sm(F(2*(q+1),(q-1)**2),L),sm(-F(2,q-1),add(E[-1],sm(-1,E[0]))))
    for i in range(M):
        check(sum(L[i])==0 and sum(PB[i])==0,'constant_kernel')
        for j in range(M):
            check(L[i][j]==M*S[i][j],'primitive_Schur_vs_Haar')
            check(PB[i][j]==affine[i][j],'PB_choice_vs_primitive')
            if i!=j:
                k=pref(words[i],words[j]); J0=F(q-1,q+1)*(q*q**(2*k)+1)
                check(-M*L[i][j]==J0,'CNNA_offdiag')
                resistance=sum(F(M)*(A[i][i]+A[j][j]-2*A[i][j])/((q-1)*q**n) for n,A in enumerate(D))
                check(resistance==2*(F(q,q-1)+N-1-k),'point_evaluation_resistance')

# Finite words of varying lengths: same prefix convention as reversed Lean storage.
for q,dep in [(2,4),(3,3),(4,2)]:
    W=[w for n in range(dep+1) for w in product(range(q),repeat=n)]
    dist=lambda a,b:F(0) if a==b else F(1,q**pref(a,b))
    for a in W:
        for b in W:
            check((dist(a,b)==0)==(a==b) and dist(a,b)==dist(b,a),'distance_axioms')
            for c in W:
                check(dist(a,c)<=max(dist(a,b),dist(b,c)),'ultrametric')

# Separate toy operator-algebra model; not a test of Lean's global completion.
P=[[F(1),F(0)],[F(0),F(0)]]
Q=[[F(1,2),F(1,2)],[F(1,2),F(1,2)]]
I=mat(2,lambda i,j:i==j)
check(mm(P,Q)!=mm(Q,P),'toy_noncommutativity')
for n in range(7):
    for w in product((P,Q),repeat=n):
        A=I; B=I
        for T in w: A=mm(A,T)
        for T in reversed(w): B=mm(B,T)
        check(tr(A)==B,'toy_adjoint_reversal')
        C=mm(B,A)
        for x,y in [(1,0),(0,1),(-1,2),(3,-1)]:
            check(x*x*C[0][0]+2*x*y*C[0][1]+y*y*C[1][1]>=0,'toy_star_square')

# Weyl staircase: exact counterexample to convergence to a single prefactor.
for q in (2,3,4,5):
    for k in range(1,10):
        lam=(q-1)*q**k; N=q**(k+1)
        before=(q-1)*q**k-F(1,2)
        check(F(N,lam)==F(q,q-1),'counting_at_jump')
        check(F(q**k,before)!=F(q,q-1),'counting_before_jump')
print('R181 EXACT PASS',sum(counts.values()),'assertions')
for key,value in sorted(counts.items()): print(key,value)
