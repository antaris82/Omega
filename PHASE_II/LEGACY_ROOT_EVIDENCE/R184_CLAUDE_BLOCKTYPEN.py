# Claude: unabhaengiges endliches Sektormodell + Blockzerlegung der erzeugten Algebra (R183-Gegenpruefung)
import numpy as np, itertools
from fractions import Fraction
def build(q,N):
    nodes=[()]; 
    for d in range(N):
        nodes+= [w+(c,) for w in nodes if len(w)==d for c in range(q)]
    edges=[w for w in nodes if len(w)>0]  # edge into node w
    eid={w:i for i,w in enumerate(edges)}
    leaves=[w for w in nodes if len(w)==N]
    def path(v,l):
        x=np.zeros(len(edges))
        for k in range(len(v)+1,len(l)+1): x[eid[l[:k]]]=1
        return x
    projs=[];info=[]
    for v in nodes:
        if len(v)==N: continue
        for b in range(2,q+1):
            L=[l for l in leaves if l[:len(v)]==v and all(c<b for c in l[len(v):])]
            C=np.array([path(v,l)-path(v,L[0]) for l in L[1:]]).T
            P=C@np.linalg.pinv(C)
            projs.append(P); info.append((v,b))
    return edges,eid,projs,info
def span_basis(mats,tol=1e-9):
    M=np.array([m.flatten() for m in mats]); U,s,Vt=np.linalg.svd(M,full_matrices=False)
    k=int((s>tol*max(1,s[0])).sum()); n=int(np.sqrt(M.shape[1])); return [Vt[i].reshape(n,n) for i in range(k)]
def algebra(gens):
    B=span_basis(gens+[np.eye(len(gens[0]))])
    while True:
        new=B+[x@y for x in B for y in gens]
        B2=span_basis(new)
        if len(B2)==len(B): return B2
        B=B2
def commutant(B):
    n=len(B[0]); I=np.eye(n)
    M=np.vstack([np.kron(X,I)-np.kron(I,X.T) for X in B])
    _,s,Vt=np.linalg.svd(M); k=int((s<1e-8).sum()); return [Vt[-i-1].reshape(n,n) for i in range(k)]
rng=np.random.default_rng(3)
def nullbasis(M,tol=1e-8):
    _,s,Vt=np.linalg.svd(M); r=int((s>tol).sum()); return Vt[r:]
def comm_of(gens):
    n=len(gens[0]); I=np.eye(n)
    M=np.vstack([np.kron(X,I)-np.kron(I,X.T) for X in gens])
    return [v.reshape(n,n) for v in nullbasis(M)]
def analyse(q,N):
    edges,eid,P,info=build(q,N)
    root=[p for p,(v,b) in zip(P,info) if v==() and b==q][0]
    U,s,_=np.linalg.svd(root); h=int((s>.5).sum()); W=U[:,:h]
    G=[W.T@p@W for p in P]
    Cm=comm_of(G)
    # center = elements of commutant commuting with commutant AND lying in algebra: use Z = A' ∩ A'' ; A''=A (finite dim semisimple)
    Cm2=comm_of(Cm)   # = A
    MA=np.array([x.flatten() for x in Cm2]).T; MC=np.array([x.flatten() for x in Cm]).T
    nb=nullbasis(np.hstack([MA,-MC]))
    Zs=[MA@v[:MA.shape[1]] for v in nb]; Zs=[z.reshape(h,h) for z in Zs]
    Zr=sum(rng.normal()*z for z in Zs); S=Zr+Zr.T
    ev,V=np.linalg.eigh(S)
    # group eigenvalues
    blocks=[]; i=0
    while i<h:
        j=i
        while j+1<h and abs(ev[j+1]-ev[i])<1e-6: j+=1
        blocks.append(V[:,i:j+1]); i=j+1
    out=[]
    for Bv in blocks:
        GA=[Bv.T@x@Bv for x in Cm2]; dA=len(span_basis(GA)) if GA else 0
        Cb=comm_of([Bv.T@g@Bv for g in G]); dC=len(Cb)
        # complex type test: commutant restricted contains X with X^2 = -I?
        typ='?'
        if dC==1: typ='R'
        elif dC==2: typ='C'
        elif dC==4: typ='H'
        out.append((Bv.shape[1],dA,dC,typ))
    print(f'q={q} N={N} dimH={h} dimA={len(Cm2)} dimA\'={len(Cm)} dimZ={len(Zs)} blocks(dimV,dimA,dimC,type)={sorted(out)}')
for q,N in [(3,2),(3,3),(4,2)]:
    analyse(q,N)
