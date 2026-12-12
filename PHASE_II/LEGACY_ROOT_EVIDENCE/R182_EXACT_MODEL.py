from fractions import Fraction as F
from itertools import product
from collections import Counter,defaultdict
from pathlib import Path
# Reuse only the independent circuit construction, not its test results.
source=Path(__file__).with_name('R181_EXACT_MODEL.py').read_text()
exec(source[:source.index('for q in range(2,11):')])
counts=Counter()
def check(ok,key):
    assert ok,key
    counts[key]+=1

def inverse(A):
    n=len(A); B=[list(map(F,r))+[F(i==j) for j in range(n)] for i,r in enumerate(A)]
    for j in range(n):
        k=next(k for k in range(j,n) if B[k][j]); B[j],B[k]=B[k],B[j]
        t=B[j][j]; B[j]=[x/t for x in B[j]]
        for k in range(n):
            if k!=j and B[k][j]:
                t=B[k][j]; B[k]=[x-t*y for x,y in zip(B[k],B[j])]
    return [r[n:] for r in B]
for q in range(2,21):
    for k in range(41):
        J=F(q-1,q+1)*(q**(2*k+1)+1)
        V=F(q*q,q+1)*q**(2*k)
        check(V==F(q,q-1)*J-F(q,q+1),'regional_kernel')
        a=(q-1)*q**k; b=q*a; C=q**(k+1)
        for x in [F(a),F(a+b,2),F(b)-F(1,2)]:
            check(x<(q-1)*C<=q*x,'counting_interval')
for q,N in [(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(5,2),(6,1),(6,2)]:
    W=list(product(range(q),repeat=N)); M=len(W)
    S=primitive_response(q,N,W)
    # Solve a grounded primitive circuit with unit source/sink; no Haar assumption.
    H=inverse([r[:-1] for r in S[:-1]])
    H=[r+[F(0)] for r in H]+[[F(0)]*M]
    E=projections(q,N,W)
    D=[add(E[k+1],sm(-1,E[k])) for k in range(N)]
    Green=mat(M,lambda i,j: sum(F(M,q**k)*A[i][j] for k,A in enumerate(D)))
    V=laplacian(mat(M,lambda i,j: F(0) if i==j else F(q*q,(q+1)*M)*q**(2*pref(W[i],W[j]))))
    for i in range(M):
        for j in range(M):
            check(Green[i][j]==((q-1)*N if i==j else (q-1)*pref(W[i],W[j])-1),'green_density')
            check(V[i][j]==F(q,q-1)*M*S[i][j]-F(q,q+1)*(F(i==j)-F(1,M)),'regional_operator')
            if i!=j:
                R=H[i][i]+H[j][j]-H[i][j]-H[j][i]
                check(R==2*(N-pref(W[i],W[j])+F(1,q-1)),'grounded_circuit_resistance')
                check(R==F(Green[i][i]+Green[j][j]-2*Green[i][j],q-1),'inverse_Haar_resistance')
# Two compressions of branch-constant harmonic extensions on a star:
# branch exit conductance (q-1)/q, branch mean removed; edge-drop map factor (q-1)/q.
# q=2,3 here are actual arities, not the internal arity code.
# The binary compression is diag(1/4,0); the ternary one has nonzero off-diagonal.
def compression(q):
    # Boundary traces of single-edge units: indicator of the selected branch,
    # or zero if that branch is outside the sector. Eliminate the root and
    # its descendant resistances via the same independent circuit solver.
    W=[(j,) for j in range(q)]
    H=primitive_response(q,1,W)
    return mat(2,lambda i,j:H[2*i][2*j] if 2*i<q and 2*j<q else 0)
A=compression(2); B=compression(3)
check(A==[[F(1,4),F(0)],[F(0),F(0)]],'binary_compression')
check(B==[[F(4,9),F(-2,9)],[F(-2,9),F(4,9)]],'ternary_compression')
# exact rank of commutation linear map on matrix units
basis=[mat(2,lambda i,j,k=k: int(i*2+j==k)) for k in range(4)]
cols=[]
for X in basis:
    cols.append([x for C in (A,B) for r in add(mm(C,X),sm(-1,mm(X,C))) for x in r])
T=tr(cols); rank=0
for j in range(4):
    piv=next((k for k in range(rank,len(T)) if T[k][j]),None)
    if piv is None: continue
    T[piv],T[rank]=T[rank],T[piv]; t=T[rank][j]; T[rank]=[x/t for x in T[rank]]
    for k in range(len(T)):
        if k!=rank:
            t=T[k][j]; T[k]=[x-t*y for x,y in zip(T[k],T[rank])]
    rank+=1
check(rank==3,'compression_commutant_rank')
check(all(r[0]+r[3]==0 for r in T),'scalar_kernel')
for k,v in sorted(counts.items()):print(k,v)
print('R182 MODEL PASS',sum(counts.values()))
