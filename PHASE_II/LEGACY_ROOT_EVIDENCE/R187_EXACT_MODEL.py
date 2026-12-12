from fractions import Fraction as F
from itertools import product, combinations
from collections import Counter
from R183_FINITE_SECTOR_MODEL import basis, projector, mul, transpose, sparse_rank
C=Counter()
def ck(cond,tag):
    assert cond,tag
    C[tag]+=1

def sub(A,B): return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def rank(A): return sparse_rank(({i:v for i,v in enumerate(r) if v} for r in A))
def nonzero(A): return any(any(r) for r in A)

def finite(q,N):
    E=[w for n in range(1,N+1) for w in product(range(q),repeat=n)]
    roots=[()]+[w for w in E if len(w)<N]
    l=[w for w in E if len(w)==N]; ix={w:i for i,w in enumerate(E)}
    full=basis(E,(),q,N)
    anchors=[(v,b) for v in roots for b in range(2,q+1)]
    P={a:projector(basis(E,*a,N)) for a in anchors}
    A={a:[r for w,r in zip(E,mul(p,full)) if len(w)==N and w!=l[-1]] for a,p in P.items()}
    h=len(l)-1
    for a in anchors:
        ck(mul(A[a],A[a])==A[a],'true_restricted_projection')
        ck(mul(full,A[a])==mul(P[a],full),'harmonic_restriction')
    # stronger than the center correction: the entire join preserves the cut
    a=((),2); b=((),3) if q>=3 else None
    if b:
        def support(anchor):
            v,r=anchor
            return {w for w in E if len(w)>len(v) and w[:len(v)]==v and all(c<r for c in w[len(v):])}
        S=support(a)
        for d in anchors:
            T=support(d)
            if T<=S:
                ck(mul(P[b],P[d])==P[d] and mul(P[d],P[b])==P[d],'supersector_commutes')
            if T<=S or not T&S:
                for e in S:
                    for f in set(E)-S:
                        ck(P[d][ix[e]][ix[f]]==0 and P[d][ix[f]][ix[e]]==0,'join_block_diagonal')
        ck(P[b][ix[(0,)]][ix[(2,)]]!=0,'mixed_witness')
    mats=[]; ranks=Counter()
    for a,b in combinations(anchors,2):
        K=sub(mul(A[a],A[b]),mul(A[b],A[a]))
        if not nonzero(K): continue
        r=rank(K); ck(r%2==0,'even_commutator_rank')
        # coordinate representation has nontrivial Gram; do not test Euclidean skewness here.
        kp=sub(mul(P[a],P[b]),mul(P[b],P[a]))
        ck(kp==[[-v for v in rr] for rr in transpose(kp)],'ambient_skew')
        ck(rank(kp)==r,'rank_restriction')
        mats.append(K);ranks[r]+=1
    rr=rank([row for M in mats for row in M])
    # sum of ranges = orthogonal complement of common kernel, by skew-adjointness.
    cs=rank([row for M in mats for row in transpose(M)])
    ck(rr==cs,'support_kernel_rank')
    print('q,N',q,N,'dimH',h,'ranks',dict(sorted(ranks.items())),'sum_support',cs,'common_kernel',h-rr,flush=True)
    if h<=26:
        # Exact maximum rank of an orthogonal union of individual commutator supports.
        # Use the algebraic criterion K_i K_j=0 (skew-adjoint relative to the same Gram).
        # Collapse equal images only if their ranks and union dimensions agree.
        uni=[]
        for M in mats:
            r=rank(M)
            if not any(r==s and rank(transpose(M)+transpose(B))==r for B,s in uni):uni.append((M,r))
        adj=[{j for j,(B,s) in enumerate(uni) if i<j and not nonzero(mul(M,B))} for i,(M,r) in enumerate(uni)]
        best=0
        def go(ids,total):
            nonlocal best
            best=max(total,best)
            for i in sorted(ids):go(ids&adj[i],total+uni[i][1])
        go(set(range(len(uni))),0)
        ck(best<=cs and best%2==0,'orthogonal_support_bound')
        print(' distinct_supports',len(uni),'maximum_orthogonal_support',best,flush=True)

def critical():
    for q in range(2,12):
        S=F(0)
        for k in range(40):
            W=F(1,q**k); m=F(q-1,q**(k+1)); J=F(q-1,q+1)*(q**(2*k+1)+1)
            c=J*m*W; S+=c
            ck(c==F((q-1)**2,q+1)*(1+F(1,q**(2*k+1))),'critical_shell')
            ck(S>=F((q-1)**2,q+1)*(k+1),'critical_growth')

def words():
    # independent model: finite words of non-axis labels after a spine height.
    def push(x,c):
        z,w=x
        return (z+1,()) if not w and c==0 else (z,w+(c,))
    def pull(x,c):
        z,w=x
        incoming=w[-1] if w else 0
        if incoming!=c:return None
        return (z,w[:-1]) if w else (z-1,())
    def height(x):return x[0]+len(x[1])
    X=[(z,w) for z in range(-3,4) for n in range(4) for w in product(range(4),repeat=n) if not w or w[0]]
    for x in X:
        for c in range(4):
            y=push(x,c)
            ck(pull(y,c)==x,'word_inverse')
            ck(height(y)-height(x)==1,'word_grade')
            for d in range(4):
                if d!=c:
                    ck(pull(y,d) is None,'word_disjoint')
                    target=push(push(x,d),c)
                    def parent(z):return pull(z,z[1][-1] if z[1] else 0)
                    ck(parent(target)!=y and parent(y)!=target,'shift_not_graph_morphism')
        z,w=x
        c=w[-1] if w else 0
        ck(push(pull(x,c),c)==x,'rootless_total_cover')

if __name__=='__main__':
    words();critical()
    for q,N in [(2,2),(3,2),(3,3),(4,2)]: finite(q,N)
    print('R187 exact assertions',sum(C.values()),dict(C),flush=True)
