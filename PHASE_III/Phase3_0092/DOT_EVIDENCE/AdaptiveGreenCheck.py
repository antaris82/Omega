from fractions import Fraction as Q
from itertools import product
from random import Random

checks = dict.fromkeys(('Kraft/boundary term','Schur/Green','Haar rates','trace/HS','resolvent'), 0)

def eq(a, b, field):
    assert a == b, (field, a, b)
    checks[field] += 1

def prefix(p, r):
    k = 0
    for a, b in zip(p,r):
        if a != b:
            break
        k += 1
    return k

def laplacian(q, leaves):
    vertices = sorted({w[:k] for w in leaves for k in range(len(w)+1)},
                      key=lambda w: (len(w), w))
    i = {w:j for j,w in enumerate(vertices)}
    t = len(vertices)
    m = len(leaves)
    L = [[Q(0) for _ in range(t+m)] for _ in range(t+m)]
    def edge(a,b,c):
        L[a][a]+=c; L[b][b]+=c; L[a][b]-=c; L[b][a]-=c
    for w in vertices:
        if w: edge(i[w], i[w[:-1]], 1)
    for j,w in enumerate(leaves): edge(i[w], t+j, q-1)
    for k in range(t):
        assert L[k][k] > 0
        nbr = [j for j in range(k+1,t+m) if L[j][k]]
        for a in nbr:
            for b in nbr:
                L[a][b]-=L[a][k]*L[k][b]/L[k][k]
    return [row[t:] for row in L[t:]]

def split(leaves, v, q):
    return [w for w in leaves if w!=v] + [v+(a,) for a in range(q)]

def matrices(q, leaves):
    mu = [Q(1,q**len(w)) for w in leaves]
    eq(sum(mu),1,'Kraft/boundary term')
    c = Q(1,q-1)
    K = [[Q(len(u)) if u==v else Q(prefix(u,v))-c for v in leaves] for u in leaves]
    for row in K:
        eq(sum(x*m for x,m in zip(row,mu)),0,'Kraft/boundary term')
    L = laplacian(q,leaves)
    m = len(leaves)
    for i,j in product(range(m), repeat=2):
        eq(sum(L[i][k]*K[k][j] for k in range(m)), int(i==j)-mu[i], 'Schur/Green')
    internals = {u[:k] for u in leaves for k in range(len(u))}
    for v in internals:
        for j in range(1,q):
            f = [int(u[:len(v)+1]==v+(0,))-int(u[:len(v)+1]==v+(j,)) for u in leaves]
            rate=(q-1)*q**len(v)
            for i in range(m):
                eq(sum(L[i][k]*f[k] for k in range(m)),mu[i]*rate*f[i], 'Haar rates')
    eq(1+len(internals)*(q-1),len(leaves),'Haar rates')
    eq(sum(mu[k]*K[k][k] for k in range(m)),sum(Q(1,q**len(v)) for v in internals),'trace/HS')
    hs2=sum(mu[i]*mu[j]*K[i][j]**2 for i,j in product(range(m),repeat=2))
    eq(hs2,Q(q,(q-1)**2)*(1-sum(x*x for x in mu)),'trace/HS')
    N=max(map(len,leaves))
    for t in (Q(0), Q(1,3), Q(2)):
        tail=[Q(1)]+[1/(1+t*(q-1)*q**n) for n in range(N)]+[Q(0)]
        a=[tail[n]-tail[n+1] for n in range(N+1)]
        def avg(n,i,j):
            w=leaves[i][:n]
            return mu[j]*q**len(w) if leaves[j][:len(w)]==w else Q(0)
        R=[[sum(a[n]*avg(n,i,j) for n in range(N+1)) for j in range(m)] for i in range(m)]
        for i in range(m):
            eq(sum(R[i]),1,'resolvent')
            for j in range(m):
                eq(R[i][j]>=0,True,'resolvent')
                eq(mu[i]*R[i][j],mu[j]*R[j][i],'resolvent')
                eq(R[i][j]+t*sum(L[i][k]*R[k][j] for k in range(m))/mu[i],int(i==j),'resolvent')
    return mu,K,hs2

rng=Random(1097)
scenarios=0
for q in range(2,7):
    for run in range(12):
        leaves=[()]
        for n in range(1+(run%6)):
            leaves=sorted(split(leaves,rng.choice(leaves),q))
        mu,K,hs=matrices(q,leaves)
        u=rng.choice(leaves)
        fine=sorted(split(leaves,u,q))
        nu,H,hs_fine=matrices(q,fine)
        for i,j in product(range(len(leaves)),repeat=2):
            A=[k for k,w in enumerate(fine) if w[:len(leaves[i])]==leaves[i]]
            B=[k for k,w in enumerate(fine) if w[:len(leaves[j])]==leaves[j]]
            pair=sum(nu[k]*nu[l]*H[k][l] for k,l in product(A,B))
            eq(pair,mu[i]*mu[j]*K[i][j],'Kraft/boundary term')
        eq(hs_fine-hs,Q(1,(q-1)*q**(2*len(u))),'trace/HS')
        scenarios+=1
print(f'{scenarios} cuts and their refinements; {sum(checks.values())} exact rational checks: {checks}')
