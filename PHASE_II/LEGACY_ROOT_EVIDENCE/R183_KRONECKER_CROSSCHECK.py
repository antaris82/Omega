# Optional independent exact rank calculation. Requires sympy, not a Lean dependency.
import sympy as sp
from sympy.polys.matrices import DomainMatrix
from R183_FINITE_SECTOR_MODEL import product, basis, projector, mul
for q,N,expected in [(2,3,42),(3,2,58),(4,2,216)]:
    E=[w for n in range(1,N+1) for w in product(range(q),repeat=n)]
    leaves=[w for w in E if len(w)==N]; h=len(leaves)-1
    C=basis(E,(),q,N); idx={w:i for i,w in enumerate(E)}
    blocks=[]
    for root in [()]+[w for w in E if len(w)<N]:
        for b in range(2,q+1):
            P=projector(basis(E,root,b,N)); PC=mul(P,C)
            A=sp.Matrix([PC[idx[w]] for w in leaves[:-1]])
            blocks.append(sp.kronecker_product(sp.eye(h),A.T)-sp.kronecker_product(A,sp.eye(h)))
    rank=DomainMatrix.from_Matrix(sp.Matrix.vstack(*blocks)).rank()
    assert rank==expected,(q,N,rank,expected)
    print('independent Kronecker rank PASS',q,N,rank)
