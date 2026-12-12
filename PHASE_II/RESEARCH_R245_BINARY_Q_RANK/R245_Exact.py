from pathlib import Path
import sys
import sympy as S
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'RESEARCH_R228_P55_CLASSIFICATION'))
from R228_IndependentDirichlet import matrix
count=0
for N in (2,3,4):
    middle=None
    for q in (3,4,5,6,7):
        A=matrix(2,q,1,N); I=S.eye(A.rows); D=A-A*A
        assert D.rank()==1
        l=S.cancel((A*D).trace()/D.trace())
        assert 0<l<1
        E=D/(l*(1-l))
        assert E*E==E and A*E==l*E and E.rank()==1
        assert A*(A-I)*(A-l*I)==S.zeros(A.rows)
        assert len(A.nullspace())>0 and len((A-I).nullspace())>0
        if middle is None: middle=E
        else: assert E==middle
        E1=A-l*E; E0=I-E-E1
        assert E0*E0==E0 and E1*E1==E1
        assert E0*E==S.zeros(A.rows) and E1*E==S.zeros(A.rows) and E0*E1==S.zeros(A.rows)
        count+=1
print('EXACT independent finite Dirichlet matrices:',count,'rank-one defect and q-independent normalized projector at fixed N; not a proof on completion')
