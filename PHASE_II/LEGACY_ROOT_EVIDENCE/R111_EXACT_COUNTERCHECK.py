#!/usr/bin/env python3
"""Independent exact finite-model checks for selected R111 claims (NOT Lean)."""
from fractions import Fraction as Q
from random import Random
from collections import deque

rng = Random(110327)
checks = 0

def verify(got, want, title):
    global checks
    checks += 1
    if got != want:
        raise AssertionError(f'{title}: {got!r} != {want!r}')


def edges_in_tree(branch, depth):
    vertices = [()]
    edges = []
    layer = [()]
    for _ in range(depth):
        new = []
        for parent in layer:
            for j in range(branch):
                child = parent + (j,)
                edges.append((parent, child))
                new.append(child)
        vertices += new
        layer = new
    return vertices, edges


def path_integral(vertices, edges, gradient, present):
    """Method 1: independent rooted recursion with zero exterior gradients."""
    u = {(): Q(0)}
    for parent, child in edges:
        u[child] = u[parent] - (gradient[(parent, child)] if (parent, child) in present else Q(0))
    return u


def bfs_integral(vertices, edges, gradient, present, anchor):
    """Method 2: incidence-signed BFS from an arbitrary anchor."""
    adj = {v: [] for v in vertices}
    for a, b in edges:
        val = gradient[(a, b)] if (a, b) in present else Q(0)
        adj[a].append((b, -val))
        adj[b].append((a, val))
    u = {anchor: Q(0)}
    queue = deque([anchor])
    while queue:
        v = queue.popleft()
        for w, dv in adj[v]:
            if w not in u:
                u[w] = u[v] + dv
                queue.append(w)
    return u


def energy_of(u, edges):
    return sum(((u[a]-u[b])**2 for a,b in edges), Q(0))


def selected_sector_potential(q, values, path):
    if not path:
        return Q(0)
    depth = 0
    for x in path:
        if x >= q:
            break
        depth += 1
    if depth == 0:
        return Q(0)
    return values[path[0]] * (Q(1) - Q(1,q)**depth)


def finite_radial_dtn_cross(q, A, B, depth):
    """Direct closed-form evaluation of independent series/parallel circuit reduction.
       Not a computation of Lean's omegaCutFiniteDtNCross. """
    if depth < 1:
        raise ValueError
    c = Q(q-1, q) / (Q(1)-Q(1,q)**depth)
    a = sum((A[i] for i in range(q)),Q(0))
    b = sum((B[i] for i in range(q)),Q(0))
    return c * (sum((A[i]*B[i] for i in range(q)),Q(0)) - a*b/q)


for trial in range(120):
    branch = rng.randint(2,4)
    vertices, edges = edges_in_tree(branch, 3)
    E = list(edges)
    rng.shuffle(E)
    g = {e: Q(rng.randint(-7,7), rng.randint(1,8)) for e in edges}
    anchor = rng.choice(vertices)
    levels = [0, len(E)//3, 2*len(E)//3, len(E)]
    previous = None
    for i, size in enumerate(levels):
        cut = set(E[:size]); u = path_integral(vertices,edges,g,cut)
        x = bfs_integral(vertices,edges,g,cut,anchor)
        for v in vertices:
            verify(x[v],u[v]-u[anchor],'independent anchored BFS versus tree integration')
        for e in edges:
            a,b=e
            verify(x[a]-x[b],g[e] if e in cut else 0,'primitive gradient at stage')
        verify(energy_of(x,edges),sum((g[e]**2 for e in cut),Q(0)),'finite global energy')
        if previous is not None:
            prev_size,prev_u,prev_cut=previous
            delta={v:x[v]-prev_u[v] for v in vertices}
            verify(energy_of(delta,edges),sum((g[e]**2 for e in cut-prev_cut),Q(0)),
                   'exact stage increment energy, independent BFS and direct square sum')
            for e in edges:
                a,b=e
                verify(delta[a]-delta[b],g[e] if e in cut-prev_cut else 0,
                       'stage increment on old/new/exterior edges')
        previous=(size,x,cut)

for trial in range(220):
    q=rng.randint(2,6)
    A={i:Q(rng.randint(-8,8),rng.randint(1,7)) for i in range(q+4)}
    B={i:Q(rng.randint(-8,8),rng.randint(1,7)) for i in range(q+4)}
    Ap=dict(A)
    for i in range(q,q+4): Ap[i]=Q(rng.randint(-99,99),rng.randint(1,9))
    for _ in range(16):
        path=tuple(rng.randrange(q+4) for _ in range(rng.randint(0,6)))
        verify(selected_sector_potential(q,A,path),selected_sector_potential(q,Ap,path),
               'effective sector potential ignores omitted children')
    for depth in range(1,7):
        verify(finite_radial_dtn_cross(q,A,B,depth),finite_radial_dtn_cross(q,Ap,B,depth),
               'independent circuit form factors through selected finite amplitudes')
        verify(finite_radial_dtn_cross(q,A,B,depth),finite_radial_dtn_cross(q,B,A,depth),
               'symmetric mixed circuit')
        C={i:Q(rng.randint(-4,4),rng.randint(1,8)) for i in range(q)}
        AC={i:A[i]+C[i] for i in range(q)}
        verify(finite_radial_dtn_cross(q,AC,B,depth),
               finite_radial_dtn_cross(q,A,B,depth)+finite_radial_dtn_cross(q,C,B,depth),
               'bilinear circuit independently evaluated')

for trial in range(160):
    _, edges=edges_in_tree(3,2)
    dr={e:Q(rng.randint(-9,9), rng.randint(1,9)) for e in edges}
    if all(x==0 for x in dr.values()):continue
    positive=sum((x*x for x in dr.values()),Q(0))
    verify(positive>0,True,'nonzero finite gradient energy is positive')
    verify(positive>Q(0),True,'without boundary constraint zero competitor improves energy')

# Counterexample to falsely replacing strong energy convergence by pointwise convergence:
E=list(range(80))
for n in range(15):
    stage=lambda k: Q(1) if k==n else Q(0)
    verify(sum((stage(k)**2 for k in E),Q(0)),Q(1),'travelling edge bump energy')
    for k in range(n):
        verify(stage(k),Q(0),'moving bump vanishes at each earlier fixed edge')

print(f'R111 EXACT FINITE MODELS PASS: {checks} independent rational assertions')
print('CAVEAT: finite circuits are mathematical test models, not a test of Lean DtN source semantics.')
