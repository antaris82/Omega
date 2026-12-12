#!/usr/bin/env python3
"""Finite rational model tests, independently recomputing graph gradients.
These are NOT Lean kernel checks and never claim coverage of infinite Omega.
"""
from fractions import Fraction as Q
from random import Random
from collections import deque
r=Random(112241)
counts={'edge_integration_independent':0,'nested_difference_energy':0,'rebase_anchor':0,
        'finite_parameter_factorization':0,'fixed_trace_variation':0,
        'negative_counterexamples':0}

for case in range(1400):
    m=r.randint(3,13)
    parent=[-1]+[r.randrange(i) for i in range(1,m)]
    values=[Q(0)]+[Q(r.randint(-7,7),r.randint(1,7)) for i in range(1,m)]
    edges=list(range(1,m))
    # rooted direct construction: U(parent)-U(child) = g(child)
    U=[Q(0)]*m
    for child in edges:
        U[child]=U[parent[child]]-values[child]
    # independent BFS integration from an arbitrary anchor
    adj=[[] for _ in range(m)]
    for child in edges:
        adj[parent[child]].append((child,-values[child]))
        adj[child].append((parent[child],values[child]))
    a=r.randrange(m)
    B=[None]*m
    B[a]=Q(0)
    todo=deque([a])
    while todo:
        v=todo.popleft()
        for w,inc in adj[v]:
            if B[w] is None:
                B[w]=B[v]+inc
                todo.append(w)
    for i in range(m):
        assert B[i]==U[i]-U[a]
        counts['edge_integration_independent']+=1
    assert sum((B[parent[e]]-B[e])**2 for e in edges)==sum(values[e]**2 for e in edges)
    counts['edge_integration_independent']+=1
    # compare independently reconstructed two nested *finite stage* potentials
    k=r.randrange(m)
    j=r.randrange(k,m)
    def stage(t):
        C=[Q(0)]*m
        active=set(edges[:t])
        for child in edges:
            C[child]=C[parent[child]]-(values[child] if child in active else Q(0))
        return C
    X,Y=stage(k),stage(j)
    new={e for e in edges[:j] if e not in edges[:k]}
    lhs=sum(((Y[parent[e]]-Y[e])-(X[parent[e]]-X[e]))**2 for e in edges)
    rhs=sum(values[e]*values[e] for e in new)
    assert lhs==rhs,(case,lhs,rhs)
    counts['nested_difference_energy']+=1
    for e in edges:
        assert ((Y[parent[e]]-Y[e])-(X[parent[e]]-X[e]))==(values[e] if e in new else Q(0))
        counts['nested_difference_energy']+=1
    # Cut rebase including the offset at the new anchor (R97 bug regression).
    b=r.randrange(m)
    X0=stage(k)
    cut_a=[x-X0[a]+U[a] for x in X0]
    cut_b=[x-X0[b]+U[b] for x in X0]
    gauge=cut_a[b]-U[b]
    for v in range(m):
        assert cut_a[v]==cut_b[v]+gauge
        counts['rebase_anchor']+=1

for case in range(1600):
    q=r.randint(2,9)
    A=[Q(r.randint(-5,5),r.randint(1,8)) for _ in range(q)]
    B=[Q(r.randint(-5,5),r.randint(1,8)) for _ in range(q)]
    outsideA=[Q(r.randint(-5,5),r.randint(1,8)) for _ in range(5)]
    outsideB=[Q(r.randint(-5,5),r.randint(1,8)) for _ in range(5)]
    # independently derive the free-centre star pairing by eliminating centre:
    ma=sum(A,Q(0))/q;mb=sum(B,Q(0))/q
    free=sum((x-ma)*(y-mb) for x,y in zip(A,B))
    formula=sum((x*y for x,y in zip(A,B)),Q(0))-sum(A,Q(0))*sum(B,Q(0))/q
    assert free==formula
    counts['finite_parameter_factorization']+=1
    for i in range(q):
        matrix_current=sum((Q(1 if i==j else 0)-Q(1,q))*B[j] for j in range(q))
        assert matrix_current==B[i]-mb
        counts['finite_parameter_factorization']+=1
    # Ambient coordinates outside the selected q do not enter.
    assert formula==sum((A[i]-ma)*(B[i]-mb) for i in range(q))
    counts['finite_parameter_factorization']+=1
    assert formula==sum((x*y for x,y in zip(A+outsideA, B+outsideB)),Q(0)) - sum((x*y for x,y in zip(outsideA,outsideB)),Q(0)) - (sum(A+outsideA,Q(0))-sum(outsideA,Q(0)))*(sum(B+outsideB,Q(0))-sum(outsideB,Q(0)))/q
    counts['finite_parameter_factorization']+=1
    # Candidate held-centre energy has provably exact strictly non-negative gap.
    m=Q(r.randint(-8,8),r.randint(1,9))
    held=sum((m-x)**2 for x in A)
    minimum=sum((ma-x)**2 for x in A)
    for i in range(q):
        assert (m-A[i])**2-(ma-A[i])**2==(m-ma)**2+2*(m-ma)*(ma-A[i])
        counts['fixed_trace_variation']+=1
    assert held-minimum==q*(m-ma)**2
    assert held>=minimum
    counts['fixed_trace_variation']+=2

# A deliberately false uniform-tightness inference.
# Unit impulses on new edges converge pointwise to zero on each fixed edge.
# Their total l2 energy remains 1, and their pairwise l2 distance is 2.
for n in range(1,100):
    g={n:Q(1)}; h={n+1:Q(1)}
    assert sum(x*x for x in g.values())==1
    assert sum(x*x for x in h.values())==1
    assert sum((g.get(e,0)-h.get(e,0))**2 for e in g.keys()|h.keys())==2
    counts['negative_counterexamples']+=3
print('R112 exact independent models PASS:',counts,'total assertions indexed',sum(counts.values()))
print('Negative check: pointwise-on-each-fixed-edge does not imply global l2 convergence.')
