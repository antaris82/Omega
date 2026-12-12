from collections import Counter
from fractions import Fraction as F
from itertools import product
from R183_FINITE_SECTOR_MODEL import basis, projector, mul

counts = Counter()
def ck(test, key):
    assert test, key
    counts[key] += 1

def edges(q,n):
    return [w for k in range(1,n+1) for w in product(range(q), repeat=k)]

def sub(A,B):
    return [[x-y for x,y in zip(a,b)] for a,b in zip(A,B)]

def nonzero(A):
    return any(any(row) for row in A)

def test(q,n):
    E = edges(q,n)
    E2 = edges(q,n+1)
    ix2 = {e:i for i,e in enumerate(E2)}
    P = projector(basis(E,(),2,n))
    Q = projector(basis(E,(0,),3,n))
    C = sub(mul(P,Q),mul(Q,P))
    ck(nonzero(C),'source_commutator')
    for c in range(q):
        # True chart transport: move the root, keep every relative word.
        Pc = projector(basis(E2,(c,),2,n+1))
        Qc = projector(basis(E2,(c,0),3,n+1))
        Cc = sub(mul(Pc,Qc),mul(Qc,Pc))
        indices = [ix2[(c,)+e] for e in E]
        for A,B in [(P,Pc),(Q,Qc),(C,Cc)]:
            for i,r in enumerate(A):
                for j,x in enumerate(r):
                    ck(x == B[indices[i]][indices[j]],'chart_transport_entries')
            outside = set(range(len(E2))) - set(indices)
            ck(all(not B[i][j] and not B[j][i] for i in outside for j in range(len(E2))), 'chart_transport_support')
        # Tip shift: change both roots at their free ends; compare actual maps T C and C' T.
        Qt = projector(basis(E2,(0,c),3,n+1))
        Z = mul(Pc,Qt)
        Z2 = mul(Qt,Pc)
        Ct = sub(Z,Z2)
        dest = [ix2[e[:-1]+(c,e[-1])] for e in E]
        ck(len(set(dest)) == len(E),'tip_edge_injective')
        TC = [[F(0)]*len(E) for _ in E2]
        for k,i in enumerate(dest): TC[i] = C[k][:]
        CT = [[row[j] for j in dest] for row in Ct]
        ck(TC != CT,'tip_intertwiner_obstructed')
        if c != 0:
            ck(not nonzero(Z),'tip_disjoint_product')
            ck(not nonzero(Z2),'tip_disjoint_reverse')
            ck(not nonzero(Ct),'tip_commutator_zero')
        else:
            # Even with overlap, a mixed coordinate outside the push range is nonzero.
            e_out = ix2[(0,1,0)]
            e_in = E.index((0,0))
            ck(e_out not in dest and TC[e_out][e_in] == 0,'axis_tip_support')
            ck(CT[e_out][e_in] != 0,'axis_tip_mixed_witness')
            print('axis witness',q,n,CT[e_out][e_in],flush=True)
    print('q,n',q,n,'source and target edge counts',len(E),len(E2),flush=True)

if __name__=='__main__':
    for q,n in [(3,2),(4,2),(3,3)]: test(q,n)
    print('R188 exact assertions',sum(counts.values()),dict(counts),flush=True)
