from itertools import combinations, permutations
from collections import deque
from fractions import Fraction

X=tuple(range(8)); U=tuple(range(1,8)); triples=list(combinations(U,3))
def mul(a,b):
    r=0
    for k in range(3):
        if b>>k&1:r^=a<<k
    for k in (4,3):
        if r>>k&1:r^=11<<(k-3)
    return r
def dot(a,b):return (a&b).bit_count()%2
def sign(t):return (-1)**sum(t[i]>t[j] for i in range(len(t)) for j in range(i+1,len(t)))
def compose(a,b):return tuple(a[b[x]] for x in X)
def closure(gs):
    G={X}; todo=deque([X])
    while todo:
        h=todo.popleft()
        for g in gs:
            k=compose(g,h)
            if k not in G:G.add(k);todo.append(k)
    return G
def walsh(g):
    result={}
    for u in U:
        c=[(v,sum((-1)**(dot(u,x)+dot(v,g[x])) for x in X)) for v in U]
        nz=[(v,a//8) for v,a in c if a]
        assert len(nz)==1 and abs(nz[0][1])==1
        result[u]=nz[0]
    return result
def action(g,t):
    w=walsh(g); out=tuple(w[u][0] for u in t)
    return tuple(sorted(out)), sign(out)*w[t[0]][1]*w[t[1]][1]*w[t[2]][1]
def invariants(gs):
    acts=[{t:action(g,t) for t in triples} for g in gs]; unseen=set(triples); result=[]
    while unseen:
        t=min(unseen); values={t:1}; todo=deque([t]); good=True
        while todo:
            u=todo.popleft()
            for a in acts:
                v,s=a[u]; target=s*values[u]
                if v in values:
                    if values[v]!=target:good=False
                else:values[v]=target;todo.append(v)
        unseen-=values.keys()
        if good:result.append(values)
    return result
singer=tuple(mul(x,2) for x in X); frob=tuple(mul(x,x) for x in X)
trans=tuple(x^1 for x in X)
shear=tuple(x^((x&2)>>1) for x in X)
cycle=tuple(((x<<1)&7)|(x>>2) for x in X)
gl=[shear,cycle]; agl=gl+[trans]; sem=[singer,frob,trans]
for name,gs,order,dim in [('GL',gl,168,0),('AGL',agl,1344,0),('AGammaL',sem,168,1),('normalizer',[singer,frob],21,3),('Singer',[singer],7,5)]:
    G=closure(gs); F=invariants(gs); assert len(G)==order and len(F)==dim
    print(name, 'order',len(G),'invariant dimension',len(F))
phi=invariants(sem)[0];assert len(phi)==7 and all(a^b^c==0 for a,b,c in phi)
print('Invariant coefficients:',sorted(phi.items()))
def p(a,b,c):
    if len({a,b,c})<3:return 0
    return sign((a,b,c))*phi.get(tuple(sorted((a,b,c))),0)
# Exact Lie stabilizer rank, no floating point.
rows=[]
for a,b,c in triples:
    rows.append([int(a==j)*p(i,b,c)+int(b==j)*p(a,i,c)+int(c==j)*p(a,b,i) for i in U for j in U])
def rank(A):
    A=[[Fraction(x) for x in r] for r in A]; k=0
    for j in range(len(A[0])):
        r=next((r for r in range(k,len(A)) if A[r][j]),None)
        if r is None:continue
        A[k],A[r]=A[r],A[k]; v=A[k][j]; A[k]=[x/v for x in A[k]]
        for r in range(k+1,len(A)):
            v=A[r][j]
            if v:A[r]=[a-v*b for a,b in zip(A[r],A[k])]
        k+=1
        if k==len(A):break
    return k
assert rank(rows)==35;print('Lie stabilizer dimension',49-rank(rows))
# Product: e0 is unit, e_i e_j=-delta_ij + sum phi_ijk e_k.
def product(i,j):
    if not i:return tuple(int(k==j) for k in X)
    if not j:return tuple(int(k==i) for k in X)
    return (-int(i==j),)+tuple(p(i,j,k) for k in U)
L=[list(map(list,zip(*(product(i,j) for j in X)))) for i in X]
def matmul(A,B):return [[sum(A[i][k]*B[k][j] for k in X) for j in X] for i in X]
checks=0
for i in U:
    assert all(L[i][a][b]==-L[i][b][a] for a in X for b in X);checks+=64
    for j in U:
        A=matmul(L[i],L[j]);B=matmul(L[j],L[i]);
        assert all(A[a][b]+B[a][b]==-2*int(i==j and a==b) for a in X for b in X);checks+=64
print('Exact Clifford entry checks:',checks)
# The orbit of the invariant line among GL label changes has eight elements.
lines=set()
for g in closure(gl):
    d={}
    for t,v in phi.items():
        t1,s=action(g,t);d[t1]=s*v
    scale=d[min(d)];lines.add(tuple(sorted((t,v*scale) for t,v in d.items())))
assert len(lines)==8;print('Distinct invariant lines for fixed additive labels:',len(lines))
# Every two-dimensional dual subspace gives a four-label quotient and quaternion subalgebra.
for a,b,c in phi:
    Q={0,a,b,c}
    annihilator=[x for x in X if all(dot(x,u)==0 for u in Q)]
    assert len(annihilator)==2
    for i in Q:
        for j in Q:
            assert all(v==0 for k,v in enumerate(product(i,j)) if k not in Q)
            for k in Q:
                left=[sum(product(i,j)[l]*product(l,k)[m] for l in Q) for m in X]
                right=[sum(product(j,k)[l]*product(i,l)[m] for l in Q) for m in X]
                assert left==right
print('Seven four-label quotients; 448 quaternion associativity basis checks')
print('PASS: all exact structural checks')
