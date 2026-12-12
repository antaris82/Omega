from fractions import Fraction as Q
from itertools import product
checks = 0
def ck(x):
    global checks
    assert x
    checks += 1

def dot(a,b): return sum(x*y for x,y in zip(a,b))
def shell(x,ids,signs):
    t=sum(signs[i]*x[i] for i in ids)/len(ids)
    return [x[i]-signs[i]*t if i in ids else Q(0) for i in range(len(x))]
for b,c in product(range(1,10),repeat=2):
    m=b+c+1; F=list(range(b+1)); G=[0]+list(range(b+1,m)); s=[Q(1)]*m; z=[Q(1)]*m; z[0]=-1; s[1]=-1
    units=[[Q(int(i==j)) for i in range(m)] for j in range(m)]
    P=lambda x:shell(x,F,s); R=lambda x:shell(x,G,z)
    u=P(units[0]); v=R(units[0]); lam=Q(b*c,(b+1)*(c+1))
    ck(dot(u,u)==Q(b,b+1)); ck(dot(v,v)==Q(c,c+1)); ck(P(R(u))==[lam*t for t in u]); ck(lam==Q(1,2) if (b,c) in ((2,3),(3,2)) else lam!=Q(1,2))
    for x in units:
        px=P(x); rx=R(x)
        ck(P(px)==px); ck(R(rx)==rx); ck(dot(px,s)==0); ck(dot(rx,z)==0)
        ck(R(px)==[px[0]*t for t in v]); ck(P(rx)==[rx[0]*t for t in u]); ck(P(R(px))==[px[0]*Q(c,c+1)*t for t in u])
    for x,y in product(units,repeat=2):
        ck(dot(P(x),y)==dot(x,P(y))); ck(dot(R(x),y)==dot(x,R(y))); ck(dot(P(x),R(y))==P(x)[0]*R(y)[0])

def prefix(a,b):
    k=0
    for x,y in zip(a,b):
        if x!=y:break
        k+=1
    return k

def J(q,l):return Q(q-1,q+1)*(q**(2*l+1)+1)
# Matrix of the normalized Haar multiplier on cylinders of depth n.
# Fix deepest finite cutoff H or use infinite energy rate for H=None.
def entry(q,n,a,b,H=None):
    l=prefix(a,b)
    r=Q(0)
    for k in range(n):
        rate=Q((q-1)*q**k)
        if H is not None:rate/=1-Q(1,q**(H-k))
        r+=rate*(q**(k+1)*int(l>=k+1)-q**k*int(l>=k))
    return r/Q(q**n)
for q in range(2,8):
    for l in range(18):
        S=sum(Q((q-1)*q**k)*(q**(k+1)-q**k) for k in range(l))
        ck(Q((q-1)*q**(2*l))-S==J(q,l))
for q,n in [(2,1),(2,2),(2,4),(3,2),(4,2),(5,2)]:
    W=list(product(range(q),repeat=n))
    for a in W:
        ck(sum(entry(q,n,a,b) for b in W)==0)
        for b in W:
            if a!=b:ck(entry(q,n,a,b)==-J(q,prefix(a,b))/q**n)
    # Direct Schur elimination of a finite tree, no Haar decomposition in solver.
    for H in range(n,min(n+2,4)+1):
        nodes=[w for h in range(H+1) for w in product(range(q),repeat=h)]
        ix={w:i for i,w in enumerate(nodes)}; size=len(nodes)
        L=[{} for _ in nodes]
        def add(i,j,v):
            t=L[i].get(j,Q(0))+v
            if t:L[i][j]=t
            else:L[i].pop(j,None)
        for w in nodes[1:]:
            i=ix[w];j=ix[w[:-1]]
            add(i,i,Q(1));add(j,j,Q(1));add(i,j,Q(-1));add(j,i,Q(-1))
        # eliminate all internal vertices (deep first)
        for w in reversed(nodes[:-q**H]):
            i=ix[w]; pivot=L[i][i]; nb=[j for j in L[i] if j!=i]
            for j in nb:
                for k in nb:add(j,k,-L[j][i]*L[i][k]/pivot)
            for j in nb:L[j].pop(i,None)
            L[i].clear()
        # Coarse block restriction to cylinder-constant leaf data.
        groups={a:[ix[w] for w in nodes[-q**H:] if w[:n]==a] for a in W}
        for a,b in product(W,repeat=2):
            val=sum(L[i].get(j,Q(0)) for i in groups[a] for j in groups[b])
            ck(val==entry(q,n,a,b,H)/q**n) # energy matrix includes normalized cylinder mass q^-n
print('R164 exact model assertions',checks)
