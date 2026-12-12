from fractions import Fraction as Q
from itertools import product

counts = {'shell': 0, 'density': 0, 'kernel': 0}
def ck(group, condition):
    assert condition, group
    counts[group] += 1

def add(a,b): return [x+y for x,y in zip(a,b)]
def scale(s,a): return [s*x for x in a]
def sub(a,b): return add(a,scale(-1,b))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def project(x,ids,sign):
    t=sum(sign[i]*x[i] for i in ids)/len(ids)
    return [x[i]-sign[i]*t if i in ids else Q(0) for i in range(len(x))]

# Independent finite coordinate model of the actual marked-shell pair.
# The shared edge is outgoing at v and incoming at w.
for b,c in [(2,3),(3,2)]:
    m=b+c+1
    for shared in range(b+1):
        F=list(range(b+1)); G=[shared]+list(range(b+1,m))
        s=[Q(1)]*m; z=[Q(1)]*m
        incoming=next(i for i in F if i!=shared)
        s[incoming]=-1; z[shared]=-1
        P=lambda x:project(x,F,s)
        R=lambda x:project(x,G,z)
        e=[Q(int(i==shared)) for i in range(m)]
        U=P(e)
        J=lambda x:scale(2,sub(P(R(x)),R(P(x))))
        S=lambda x:sub(scale(2,P(x)),x)
        T=lambda x:sub(scale(2,R(x)),x)
        M=lambda x:J(S(x))
        V=J(U)
        phi=lambda x,y:add(scale(x,U),scale(y,V))
        ck('shell',P(R(P(U)))==scale(Q(1,2),U))
        ck('shell',dot(U,U)>0)
        ck('shell',dot(U,V)==0 and dot(U,U)==dot(V,V))
        for x,y in product([Q(-3,2),Q(-1),Q(0),Q(1),Q(7,3)],repeat=2):
            D=phi(x,y)
            ck('shell',J(D)==phi(-y,x))
            ck('shell',S(D)==phi(x,-y))
            ck('shell',M(D)==phi(y,x))
            ck('shell',J(J(D))==scale(-1,D))
            ck('shell',M(M(D))==S(S(D))==D)
            ck('shell',M(S(D))==scale(-1,S(M(D))))
            ck('shell',J(J(J(J(D))))==D)
            ck('shell',S(T(D))==J(D))
            ck('shell',dot(D,D)==(x*x+y*y)*dot(U,U))
            ck('shell',dot(D,S(D))==(x*x-y*y)*dot(U,U))
            if x or y:
                ck('shell',all(X!=D for X in [J(D),J(J(D)),J(J(J(D)))]))

# Exact Haar-analysis of arbitrary cylinder data: repeatedly average over
# the last letters, take the differences, then weight the detail pairing.
# It does not calculate matrix entries from the proposed prefix formula.
def energy(q,n,f,g):
    if n==0:return Q(0)
    size=q**(n-1)
    fm=[sum(f[i*q:i*q+q],Q(0))/q for i in range(size)]
    gm=[sum(g[i*q:i*q+q],Q(0))/q for i in range(size)]
    fd=[f[i]-fm[i//q] for i in range(q**n)]
    gd=[g[i]-gm[i//q] for i in range(q**n)]
    return energy(q,n-1,fm,gm)+Q((q-1)*q**(n-1),q**n)*dot(fd,gd)

def lcp(a,b):
    n=0
    for x,y in zip(a,b):
        if x!=y:break
        n+=1
    return n

def contribution(q,n):
    return sum(Q((q-1)*q**k*(q**(k+1)-q**k)) for k in range(n))
def magnitude(q,l): return Q(q-1,q+1)*(q**(2*l+1)+1)

for q,n in [(1,0),(1,3),(2,0),(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(5,2),(7,2)]:
    W=list(product(range(q),repeat=n)); C=q**n
    D=[[Q(C if i==j else 0) for i in range(C)] for j in range(C)]
    for i,a in enumerate(W):
        if n:
            f=D[i]; m=[sum(f[k*q:k*q+q],Q(0))/q for k in range(q**(n-1))]
            ck('density',m==[Q(q**(n-1) if k==i//q else 0) for k in range(q**(n-1))])
        vals=[]
        for j,b in enumerate(W):
            ck('density',Q(dot(D[i],D[j]),C)==(C if i==j else 0))
            E=energy(q,n,D[i],D[j]); vals.append(E)
            ck('kernel',E==(contribution(q,n) if i==j else -magnitude(q,lcp(a,b))))
            if i!=j:
                l=lcp(a,b)
                ck('kernel',(q+1)*E==-(q-1)*(q**(2*l+1)+1))
        ck('kernel',sum(vals)==0)
    # Check bilinear reconstruction on two independent non-indicator data sets.
    f=[Q((i*i+2*i+1)%11-5,3) for i in range(C)]
    g=[Q((i*7+2)%13-6,5) for i in range(C)]
    K=[[contribution(q,n) if i==j else -magnitude(q,lcp(a,b)) for j,b in enumerate(W)] for i,a in enumerate(W)]
    E=sum((f[i]*K[i][j]*g[j] for i in range(C) for j in range(C)),Q(0))/C**2
    ck('kernel',energy(q,n,f,g)==E)
    # Difference form with factor 1/2 and uniform cylinder weights.
    E2=sum((magnitude(q,lcp(a,b))*(f[i]-f[j])*(g[i]-g[j]) for i,a in enumerate(W) for j,b in enumerate(W) if i!=j),Q(0))/(2*C*C)
    ck('kernel',energy(q,n,f,g)==E2)
print('R165 exact model assertions',counts,'total',sum(counts.values()))
