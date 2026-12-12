from fractions import Fraction as Q
from itertools import product
from random import Random
from collections import Counter

rng = Random(93031)
counts = Counter()
def check(key, a, b=True):
    assert a == b, (key, a, b)
    counts[key] += 1

def transpose(a): return list(map(list, zip(*a)))
def matmul(a,b): return [[sum(x*y for x,y in zip(row,col)) for col in transpose(b)] for row in a]
def add(a,b): return [[x+y for x,y in zip(u,v)] for u,v in zip(a,b)]
def scale(s,a): return [[s*x for x in row] for row in a]
def sub(a,b): return add(a,scale(-1,b))
def eye(n): return [[Q(i==j) for j in range(n)] for i in range(n)]
def inv(a):
    n=len(a); w=[r[:]+s for r,s in zip(a,eye(n))]
    for i in range(n):
        j=next(j for j in range(i,n) if w[j][i]); w[i],w[j]=w[j],w[i]
        w[i]=[x/w[i][i] for x in w[i]]
        for j in range(n):
            if j!=i:
                c=w[j][i]; w[j]=[x-c*y for x,y in zip(w[j],w[i])]
    return [r[n:] for r in w]
def mv(a,x): return [sum(t*u for t,u in zip(row,x)) for row in a]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def trace(a): return sum(a[i][i] for i in range(len(a)))
def power(a,n):
    b=eye(len(a))
    for _ in range(n): b=matmul(b,a)
    return b

def wave(k,r):
    d=1+k*k*r
    return [[(1-k*k*r)/d,2*k/d],[-2*k*r/d,(1-k*k*r)/d]]
def metric(r): return [[r,Q(0)],[Q(0),Q(1)]]
def form(a,g): return matmul(transpose(a),matmul(g,a))
for _ in range(120):
    r=Q(rng.randrange(1,80),rng.randrange(1,8)); k=Q(rng.randrange(-8,9),rng.randrange(1,12)); l=Q(rng.randrange(-8,9),rng.randrange(1,12))
    g=metric(r); a,b=wave(k,r),wave(l,r)
    f=4*r*(k-l)**2/((1+k*k*r)*(1+l*l*r))
    check('closed wave difference',form(sub(a,b),g),scale(f,g))
    s=k*k*r; f=16*s**3/((1+4*s)*(1+s)**2)
    check('closed doubling difference',form(sub(wave(2*k,r),matmul(a,a)),g),scale(f,g))
    check('local doubling bound',f<=16*s**3)
    check('Cayley energy',form(a,g),g)
    # Compare many steps with a finer dyadic partition, at exactly equal total parameter.
    m=rng.randrange(1,5); j=rng.randrange(1,4)
    c=power(a,m); d=power(wave(k/2**j,r),m*2**j)
    bound=Q(4,9)*m*m*k**6*r**3*(1-Q(1,4**j))**2
    actual=form(sub(c,d),g)
    check('global dyadic bound x',actual[0][0]<=bound*r)
    check('global dyadic bound p',actual[1][1]<=bound)
    check('scalar difference form',actual[0][1],Q(0))

# Adaptive full-prefix cuts, direct kernel differences on a common refinement.
def prefix(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y: break
        n+=1
    return n
def kernel(q,a,b): return Q(len(a)) if a==b else Q(prefix(a,b))-Q(1,q-1)
def mass(q,a): return Q(1,q**len(a))
def split(q,F,u): return [a for a in F if a!=u]+[u+(i,) for i in range(q)]
for q in range(2,7):
    for _ in range(15):
        F=[()]
        for _ in range(rng.randrange(1,8)): F=split(q,F,rng.choice(F))
        H=F[:]
        for _ in range(rng.randrange(1,5)): H=split(q,H,rng.choice(H))
        p={u:next(a for a in F if u[:len(a)]==a) for u in H}
        norm=sum(mass(q,u)*mass(q,v)*(kernel(q,u,v)-kernel(q,p[u],p[v]))**2 for u,v in product(H,repeat=2))
        check('adaptive HS difference',norm,Q(q,(q-1)**2)*(sum(mass(q,u)**2 for u in F)-sum(mass(q,u)**2 for u in H)))
        check('adaptive inverse trace',sum(mass(q,u)*kernel(q,u,u) for u in F),sum(mass(q,u)*len(u) for u in F))
        for u in F:
            G=split(q,F,u); children=[a for a in G if a[:len(u)]==u]
            for i in children:
                d=[(q-1)*(kernel(q,i,j)-kernel(q,u,u)) for j in children]
                check('actual scaled Green row mean',sum(d),0)
                check('actual scaled Green square row',sum(x*x for x in d),q*(q-1))

# Grounded network solve, with additional cycle edges. Incidence sign is + at head.
def solve(n,edges,R,f):
    a=[[Q(0) for _ in range(n)] for _ in range(n)]
    for (s,t),r in zip(edges,R):
        c=1/r; a[s][s]+=c; a[t][t]+=c; a[s][t]-=c; a[t][s]-=c
    u=[Q(0)]+mv(inv([row[1:] for row in a[1:]]),f[1:]); i=[(u[t]-u[s])/r for (s,t),r in zip(edges,R)]
    div=[Q(0)]*n
    for (s,t),x in zip(edges,i): div[t]+=x; div[s]-=x
    check('independent network divergence',div,f)
    return u,i
for _ in range(100):
    n=rng.randrange(3,8); edges=[(rng.randrange(i),i) for i in range(1,n)]; edges+= [(n-1,0),(0,1)]
    R=[Q(rng.randrange(1,10),rng.randrange(1,8)) for _ in edges]; S=[Q(rng.randrange(1,10),rng.randrange(1,8)) for _ in edges]
    f=[Q(rng.randrange(-6,7)) for _ in range(n-1)]; f=[-sum(f)]+f
    g=[Q(rng.randrange(-6,7)) for _ in range(n-1)]; g=[-sum(g)]+g
    u,i=solve(n,edges,R,f); v,j=solve(n,edges,S,f); w,k=solve(n,edges,S,g)
    check('network mixed perturbation',dot(g,[a-b for a,b in zip(v,u)]),sum((s-r)*a*b for r,s,a,b in zip(R,S,i,k)))
    check('network reciprocity',dot(g,v),dot(f,w))
    check('network incidence',dot(g,u),sum((u[t]-u[s])*a for (s,t),a in zip(edges,k)))

# Basis-independent finite trace; an isometry need not preserve the response.
for _ in range(75):
    n=rng.randrange(2,7); a=[[Q(rng.randrange(-4,5)) for _ in range(n)] for _ in range(n)]; u=eye(n)
    for i in range(n-1): u[i][i+1]=Q(rng.randrange(-4,5))
    v=inv(u); check('trace cyclic',trace(matmul(a,u)),trace(matmul(u,a)))
    check('trace similarity',trace(matmul(matmul(u,a),v)),trace(a))
A=[[Q(1),Q(0)],[Q(0),Q(2)]]; U=[[Q(0),Q(1)],[Q(1),Q(0)]]
check('isometry alone negative control',matmul(transpose(U),U),eye(2))
check('isometry alone negative control',matmul(A,U)!=matmul(U,A))
# Compression of both forms still does not imply intertwining for an embedding.
U=[[Q(3,5)],[Q(4,5)]]; A=[[Q(41,25)]]; Ap=[[Q(1),Q(0)],[Q(0),Q(2)]]
D=sub(matmul(Ap,U),matmul(U,A))
check('compression isometry',matmul(transpose(U),U),eye(1))
check('compression stiffness',form(U,Ap),A)
check('compression defect orthogonal',matmul(transpose(U),D),[[Q(0)]])
check('compression second moment defect',form(D,eye(2)),sub(form(U,matmul(Ap,Ap)),matmul(A,A)))
check('compression defect nonzero',form(D,eye(2)),[[Q(144,625)]])
B=[[Q(0),Q(1)],[-A[0][0],Q(0)]]
Bp=[[Q(0),Q(0),Q(1),Q(0)],[Q(0),Q(0),Q(0),Q(1)],[-Q(1),Q(0),Q(0),Q(0)],[Q(0),-Q(2),Q(0),Q(0)]]
L=[[U[0][0],Q(0)],[U[1][0],Q(0)],[Q(0),U[0][0]],[Q(0),U[1][0]]]
for k in (Q(0),Q(1,7),Q(-2,3),Q(4)):
    R=inv(sub(eye(2),scale(k,B))); Rp=inv(sub(eye(4),scale(k,Bp)))
    C=matmul(R,add(eye(2),scale(k,B))); Cp=matmul(Rp,add(eye(4),scale(k,Bp)))
    check('Cayley transport defect',sub(matmul(Cp,L),matmul(L,C)),scale(2*k,matmul(matmul(Rp,sub(matmul(Bp,L),matmul(L,B))),R)))
# A phase with high spectral rate and exact energy can have a large phase error.
for k in (Q(1,8),Q(1,32),Q(1,128)):
    r=Q(100)/k**2; a=wave(k,r); b=power(wave(k/2,r),2); g=metric(r)
    check('high mode obstruction',form(sub(a,b),g)[1][1]>3)
print('PASS',sum(counts.values()),'exact rational checks')
for k,v in sorted(counts.items()): print(k,v)
