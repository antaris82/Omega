from fractions import Fraction as F
from itertools import product
from collections import Counter

counts=Counter()
def check(ok,key):
    assert ok,key
    counts[key]+=1

def transpose(A): return [list(r) for r in zip(*A)]
def mul(A,B):
    BT=transpose(B)
    return [[sum((x*y for x,y in zip(a,b) if x and y),F(0)) for b in BT] for a in A]
def inverse(A):
    n=len(A)
    B=[list(map(F,r))+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j]); B[j],B[k]=B[k],B[j]
        t=B[j][j]; B[j]=[x/t for x in B[j]]
        for k in range(n):
            if k!=j and B[k][j]:
                t=B[k][j]; B[k]=[x-t*y for x,y in zip(B[k],B[j])]
    return [r[n:] for r in B]

def basis(edges,root,arity,N):
    # Columns are differences of path flows to terminals. Interior Kirchhoff,
    # including at the sector root, follows from cancellation at the endpoints.
    leaves=[root+t for t in product(range(arity),repeat=N-len(root))]
    last=leaves[-1]
    def path(w): return {w[:d] for d in range(len(root)+1,len(w)+1)}
    paths=[path(w) for w in leaves[:-1]]; ref=path(last)
    return [[F(int(e in p)-int(e in ref)) for p in paths] for e in edges]

def projector(C):
    CT=transpose(C)
    return mul(mul(C,inverse(mul(CT,C))),CT)

def sparse_rank(rows):
    piv={}
    for r in rows:
        while r:
            j=min(r); a=r[j]
            if j not in piv:
                piv[j]={k:v/a for k,v in r.items()}
                break
            for k,v in piv[j].items():
                val=r.get(k,F(0))-a*v
                if val:r[k]=val
                elif k in r: del r[k]
    return len(piv)

def commute_rows(A):
    d=len(A)
    for i in range(d):
        for j in range(d):
            r={}
            for k in range(d):
                if A[k][j]:
                    h=i*d+k; v=r.get(h,F(0))+A[k][j]
                    if v:r[h]=v
                    elif h in r:del r[h]
                if A[i][k]:
                    h=k*d+j; v=r.get(h,F(0))-A[i][k]
                    if v:r[h]=v
                    elif h in r:del r[h]
            if r:yield r

def run(q,N):
    E=[w for n in range(1,N+1) for w in product(range(q),repeat=n)]
    leaves=[w for w in E if len(w)==N]
    roots=[()]+[w for w in E if len(w)<N]
    idx={w:i for i,w in enumerate(E)}
    C=basis(E,(),q,N); Pfull=projector(C); h=len(leaves)-1; k=len(E)-h
    matrices=[]
    projected=[]
    central=None
    for root in roots:
        for b in range(2,q+1):
            D=basis(E,root,b,N); P=projector(D)
            check(P==transpose(P),'symmetric');check(mul(P,P)==P,'idempotent')
            check(mul(Pfull,P)==P and mul(P,Pfull)==P,'full_response_reduces')
            # Coordinate representation on full root harmonic subspace.
            PC=mul(P,C); A=[PC[idx[w]] for w in leaves[:-1]]
            check(mul(C,A)==PC,'representation_intertwines')
            matrices.append(A)
            projected.append(P)
            if root==(q-1,)*(N-1) and b==2:
                central=P
                check(len(D[0])==1,'central_rank_one')
            depth=N-len(root)
            conductance=F((b-1)*b**(depth-1),b**depth-1)
            for i in range(q):
                for j in range(q):
                    expected=conductance*(F(i==j)-F(1,b)) if i<b and j<b else F(0)
                    check(P[idx[root+(i,)]][idx[root+(j,)]]==expected,'first_edge_formula')
    for A in matrices:
        for row in commute_rows(A):
            check(sum((v for j,v in row.items() if j//h==j%h),F(0))==0,'identity_commutes')
    assert central is not None
    for P in projected:
        check(mul(central,P)==mul(P,central),'central_projection_commutes')
    r=sparse_rank(row for A in matrices for row in commute_rows(A))
    dim=h*h-r
    # Full root projector is among generators, so off-diagonal blocks vanish;
    # on its kernel all generators vanish and every endomorphism commutes.
    print(f'q={q} N={N} edges={len(E)} generators={len(matrices)} harmonic={h} common_kernel={k} rank={r} commutant_harmonic={dim} commutant_total={dim+k*k}',flush=True)

if __name__ == "__main__":
    for q,N in [(2,1),(2,2),(2,3),(3,1),(3,2),(3,3),(4,1),(4,2)]: run(q,N)
    print('R183 finite-sector exact model PASS',sum(counts.values()),dict(counts))
