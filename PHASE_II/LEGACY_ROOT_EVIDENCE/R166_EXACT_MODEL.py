from fractions import Fraction as Q
from itertools import product
from collections import Counter
from random import Random

counts=Counter()
def ck(group, condition):
    assert condition, (group, counts[group])
    counts[group]+=1

def dot(x,y): return sum((a*b for a,b in zip(x,y)),Q(0))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(t,x): return tuple(t*a for a in x)
def mm(A,B): return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(len(B))),Q(0)) for j in range(len(B[0]))) for i in range(len(A)))
def mv(A,x): return tuple(dot(row,x) for row in A)
def ma(A,B): return tuple(add(a,b) for a,b in zip(A,B))
def ms(t,A): return tuple(scale(t,row) for row in A)
def ident(n): return tuple(tuple(Q(i==j) for j in range(n)) for i in range(n))
def projector(n,ids,signs):
    c=tuple(tuple(Q(i==j and i in ids) for j in range(n)) for i in range(n))
    v=tuple(Q(signs[ids.index(i)]) if i in ids else Q(0) for i in range(n))
    return ma(c,tuple(tuple(-v[i]*v[j]/len(ids) for j in range(n)) for i in range(n)))
# Build projections from the actual signed finite-edge geometry. Two shells share precisely e=0.
for b,c in [(2,3),(3,2)]:
    for sign1,sign2 in product((-1,1),repeat=2):
        n=b+c+1; P=projector(n,list(range(b+1)),[sign1]+[1]*b)
        Qp=projector(n,[0]+list(range(b+1,n)),[sign2]+[1]*c)
        I=ident(n); S=ma(ms(2,P),ms(-1,I)); J=ms(2,ma(mm(P,Qp),ms(-1,mm(Qp,P)))); F=mm(J,S)
        U=mv(P,tuple(Q(i==0) for i in range(n))); JU=mv(J,U)
        phi=lambda x,y:add(scale(x,U),scale(y,JU))
        R=ma(I,J); Jinv=ms(-1,J); Rinv=ms(Q(1,2),ma(I,Jinv))
        ck('geometry',dot(U,U)>0 and dot(U,JU)==0 and dot(U,U)==dot(JU,JU))
        for x,y in product((Q(-2),Q(-1,3),Q(0),Q(1),Q(5,2)),repeat=2):
            z=phi(x,y)
            ck('spin',mv(J,z)==phi(-y,x)); ck('spin',mv(mm(J,J),z)==scale(-1,z))
            ck('spin',mv(mm(mm(J,J),mm(J,J)),z)==z)
            if x or y:
                for k in (J,mm(J,J),mm(J,mm(J,J))): ck('period',mv(k,z)!=z)
            ck('spin',mv(mm(mm(J,S),Jinv),z)==mv(ms(-1,S),z))
            ck('spin',mv(mm(mm(J,F),Jinv),z)==mv(ms(-1,F),z))
            ck('quarter',mv(mm(R,R),z)==scale(2,mv(J,z)))
            ck('quarter',mv(mm(R,Rinv),z)==z); ck('quarter',mv(mm(Rinv,R),z)==z)
            ck('quarter',mv(mm(mm(R,S),Rinv),z)==mv(F,z))
            ck('quarter',mv(mm(mm(R,F),Rinv),z)==mv(ms(-1,S),z))
            ck('quarter',mv(mm(mm(R,R),mm(R,R)),z)==scale(-4,z))
            for a,b0 in product((Q(-1,2),Q(0),Q(2,3)),repeat=2):
                V=ma(ms(a,S),ms(b0,F)); ck('vector',mv(mm(V,V),z)==scale(a*a+b0*b0,z))
                ck('vector',mv(mm(mm(J,V),Jinv),z)==mv(ms(-1,V),z))
                ck('vector',mv(mm(mm(mm(J,J),V),mm(Jinv,Jinv)),z)==mv(V,z))
                ck('vector',mv(mm(mm(R,V),Rinv),z)==mv(ma(ms(-b0,S),ms(a,F)),z))
# Independent multilevel Haar decomposition via block-average on leaf arrays (not the closed kernel).
def energy(q,n,f,g):
    total=Q(0)
    for k in range(n,0,-1):
        mf=[sum(f[i:i+q],Q(0))/q for i in range(0,len(f),q)]
        mg=[sum(g[i:i+q],Q(0))/q for i in range(0,len(g),q)]
        df=[v-mf[i//q] for i,v in enumerate(f)]; dg=[v-mg[i//q] for i,v in enumerate(g)]
        total+=Q((q-1)*q**(k-1),q**k)*dot(df,dg)
        f,g=mf,mg
    return total

def lcp(a,b):
    for i,(x,y) in enumerate(zip(a,b)):
        if x!=y:return i
    return len(a)

rng=Random(166)
for q,n in ((1,1),(2,1),(2,2),(2,3),(2,4),(3,1),(3,2),(3,3),(4,2)):
    words=list(product(range(q),repeat=n)); C=len(words)
    indicators=[tuple(Q(i==j) for j in range(C)) for i in range(C)]
    densities=[scale(C,f) for f in indicators]
    for i,a in enumerate(words):
        for j,b in enumerate(words):
            m=energy(q,n,densities[i],densities[j]); e=energy(q,n,indicators[i],indicators[j]); L=C*e
            target=Q(q-1,q+1)*(q**(2*n)-1) if i==j else -Q(q-1,q+1)*(q**(2*lcp(a,b)+1)+1)
            ck('matrix',m==target); ck('matrix',e==m/C**2); ck('matrix',L==m/C)
    for _ in range(12):
        f,g,h=[tuple(Q(rng.randrange(-5,6),rng.randrange(1,5)) for i in words) for _ in range(3)]
        a,b=Q(-2,3),Q(3,7); E=energy(q,n,f,g)
        ck('linearity',energy(q,n,scale(a,f),scale(b,g))==a*b*E)
        ck('linearity',energy(q,n,add(f,h),g)==E+energy(q,n,h,g))
        ck('linearity',energy(q,n,f,add(g,h))==E+energy(q,n,f,h))
        ck('refinement',energy(q,n+1,[x for x in f for _ in range(q)],[x for x in g for _ in range(q)])==E)
print('R166 exact rational model assertions',dict(counts),'total',sum(counts.values()))
