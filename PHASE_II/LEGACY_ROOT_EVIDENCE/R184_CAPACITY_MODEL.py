from fractions import Fraction as F
from itertools import product
from collections import Counter
from pathlib import Path
source=Path(__file__).with_name('R181_EXACT_MODEL.py').read_text()
exec(source[:source.index('for q in range(2,11):')])
counts=Counter()
def check(condition,key):
    assert condition,key
    counts[key]+=1
for q,N in [(2,1),(2,2),(2,3),(2,4),(2,5),(3,1),(3,2),(3,3),(4,1),(4,2),(5,1),(5,2),(6,2)]:
    W=list(product(range(q),repeat=N)); M=len(W)
    S=primitive_response(q,N,W)
    for i,a in enumerate(W):
        u=[F(1) if a==b else F((q-1)*pref(a,b)-1,(q-1)*N) for b in W]
        check(sum(u)==0,'mean_zero')
        check(u[i]==1,'cylinder_value')
        Su=[sum(x*y for x,y in zip(row,u)) for row in S]
        for j in range(M):
            check(Su[j]==F(M*(i==j)-1,M*N),'primitive_Riesz')
        E=sum(x*y for x,y in zip(u,Su)); norm=sum(x*x for x in u)/M
        check(E==F(1,N),'energy')
        check(norm<=E,'form_bound')
        # A basis of all mean-free perturbations preserving u[i]=1.
        inds=[j for j in range(M) if j!=i]
        for j in inds[1:]:
            k=inds[0]
            check(Su[j]==Su[k],'variation_orthogonality')
            check(S[j][j]+S[k][k]-2*S[j][k]>0,'variation_positive')
print('PASS',sum(counts.values()),dict(counts))
