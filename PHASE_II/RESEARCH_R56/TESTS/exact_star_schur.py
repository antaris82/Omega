#!/usr/bin/env python3
"""Exact rational sanity checks; does NOT kernel-verify an Omega chart."""
from fractions import Fraction as F
import itertools,json
# A primitive n-leaf unit star minimized over an internal center.
def dtn(n):
    assert n>=2
    return [[F(int(i==j))-F(1,n) for j in range(n)] for i in range(n)]
def energy(vals):
    o=sum(vals,F(0))/len(vals)
    return sum(((v-o)**2 for v in vals),F(0))
def quad(mat,vals):
    return sum((vals[i]*mat[i][j]*vals[j] for i in range(len(vals)) for j in range(len(vals))),F(0))
cases=0
for n in (2,3,4,5):
    M=dtn(n)
    assert all(sum(row,F(0))==0 for row in M)
    assert all(M[i][j]==-F(1,n) for i in range(n) for j in range(n) if i!=j)
    for vals in itertools.product([F(-2),F(0),F(3)],repeat=n):
        assert energy(vals)==quad(M,vals)
        cases+=1
M3=dtn(3);M2=dtn(2)
assert M3[0][1]==F(-1,3) and M2[0][1]==F(-1,2) and M3[0][1]!=M2[0][1]
# an effective graph triangle on 3 terminals, despite primitive tree containing only 3 star edges.
effective={(i,j) for i in range(3) for j in range(i+1,3) if M3[i][j]!=0}
assert effective=={(0,1),(1,2),(0,2)}
result={'model':'unit-weight primitive star with Schur-eliminated center',
 'exact_cases':cases,'primitive_edges':3,'primitive_cycle':False,
 'effective_edges':3,'effective_triangle':True,
 'three_terminal_offdiag':str(M3[0][1]),'two_terminal_new_problem_offdiag':str(M2[0][1]),
 'full_DtN_principal_submatrix_neq_new_2terminal_DtN':True,
 'status':'EXACT_RATIONAL_FINITE_MODEL_PASS_NOT_LEAN_NOT_G173'}
print(json.dumps(result,ensure_ascii=False,indent=2))
