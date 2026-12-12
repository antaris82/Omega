#!/usr/bin/env python3
"""Independent exact finite *model* tests. This is not a Lean kernel test."""
from fractions import Fraction as F
import itertools,json,math

def matmul(a,b):return [[sum((a[i][k]*b[k][j] for k in range(len(b))),F(0)) for j in range(len(b[0]))] for i in range(len(a))]
def quad(a,x):return sum((x[i]*a[i][j]*x[j] for i in range(len(x)) for j in range(len(x))),F(0))
def sumsq(a,b,g):return sum((g[i]*g[j]/sum(g)*(a[i]-a[j])*(b[i]-b[j]) for i in range(len(g)) for j in range(i+1,len(g))),F(0))
def star_lap(g):
 s=sum(g);return [[(g[i] if i==j else F(0))-g[i]*g[j]/s for j in range(len(g))] for i in range(len(g))]
def solve_lap(g,x):
 center=sum((q*y for q,y in zip(g,x)),F(0))/sum(g)
 return sum((q*(y-center)**2 for q,y in zip(g,x)),F(0))
# Primitive graph has k spokes (no simple cycle). The DtN offdiag response has complete graph for g_i>0.
checks=0
for gg in ((1,1,1),(1,2,3),(2,3,5),(1,1,1,1)):
 g=[F(v) for v in gg]; k=len(g); L=star_lap(g)
 assert all(sum(row)==0 for row in L)
 assert all(L[i][j]<0 for i in range(k) for j in range(k) if i!=j)
 for xs in itertools.product(range(-2,3),repeat=k):
  x=[F(a) for a in xs]
  E=solve_lap(g,x);Q=quad(L,x);P=sumsq(x,x,g)
  assert E==Q==P,(g,x,E,Q,P)
  checks+=1

# Difference between full-response principal submatrix and re-minimizing for fewer terminals.
g=[F(1),F(1),F(1)]; full=star_lap(g)
principal=[[full[i][j] for j in [0,1]] for i in [0,1]]
reduced=star_lap(g[:2]);assert principal!=reduced
assert principal==[[F(2,3),F(-1,3)],[F(-1,3),F(2,3)]]
assert reduced==[[F(1,2),F(-1,2)],[F(-1,2),F(1,2)]]
# Unit multiplication modulo q^n preserves congruences at all levels, but does not select unique arithmetic.
def first_diff(x,y,q,n):
 for j in range(n):
  if (x//q**j)%q != (y//q**j)%q:return j
 return n
unit_checks=0
for q,n in ((2,4),(4,2),(4,3),(6,2)):
 size=q**n
 units=[u for u in range(size) if math.gcd(u,q)==1]
 for u in units:
  assert len({u*x%size for x in range(size)})==size
  for x in range(size):
   for y in range(size):
    assert first_diff(x,y,q,n)==first_diff(u*x%size,u*y%size,q,n)
    unit_checks+=1
# q=4,n=4: 2-adic finite valuation bound (all pairs of small residues)
valuation_checks=0
for x in range(4**3):
 for y in range(4**3):
  if x==y:continue
  d=abs(x-y);k=first_diff(x,y,4,3)
  v2=0
  while d%2==0:v2+=1;d//=2
  assert v2 in (2*k,2*k+1)
  valuation_checks+=1
# C10/C5 algebra and section for actual cyclic group model; Lean implementation in R54C already externally checked.
for a in range(10):
 for b in range(10):assert (a+b)%5==((a%5)+(b%5))%5
for a in range(5):
 for b in range(5):assert (6*((a+b)%5))%10==((6*a)%10+(6*b)%10)%10
assert [k for k in range(10) if k%5==0]==[0,5]
result={
 'schema':'cnna.r55.layer-exact-tests.v1',
 'status':'PASS_EXACT_FINITE_MODEL_ONLY',
 'tested_energies':checks,
 'star_graph_premise':'primitive star with distinct leaves and positive rational conductances',
 'effective_laplacian':'diag(g)-g*g^T/sum(g); all distinct terminal pairs coupled',
 'response_cycle_for_k_ge_3':True,
 'original_primitive_graph_acyclic':True,
 'unit_action_pairs':unit_checks,
 '4_to_2_adic_valuation_pairs':valuation_checks,
 'principal_block_vs_reminimization':{'full_3_star_pair_block':[[(str(v)) for v in row] for row in principal],'reminimized_2_star':[[(str(v)) for v in row] for row in reduced],'not_equal':True},
 'warning':'Finite rational model is NOT an execution of the real Ω omegaFiniteDtNMatrix or a Lean kernel proof; its transfer requires exact source-specific lemmas.'}
print(json.dumps(result,ensure_ascii=False,indent=2))
with open(__file__.rsplit('/',2)[0]+'/EXACT_TEST_RESULTS.json','w',encoding='utf8') as f:json.dump(result,f,ensure_ascii=False,indent=2)
