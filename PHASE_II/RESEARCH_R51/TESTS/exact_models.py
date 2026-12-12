"""Independent, exact finite tests for candidate R51 models; NOT Lean proofs."""
from fractions import Fraction as Q
import json, hashlib

# Index-based abstract cyclic covering: additive residue classes.
cyc_hom = lambda x: x % 5
kernel=[a for a in range(10) if cyc_hom(a)==0]
assert kernel == [0,5]
for a in range(10):
    for b in range(10):
        assert cyc_hom((a+b)%10)==(cyc_hom(a)+cyc_hom(b))%5
sec=lambda a:(6*a)%10
for a in range(5):
    assert cyc_hom(sec(a))==a
    for b in range(5):
        assert sec((a+b)%5)==(sec(a)+sec(b))%10

# Exact quadratic field Q(√5), elements a+b√5 with rational a,b.
def add(x,y):return x[0]+y[0],x[1]+y[1]
def mul(x,y):return x[0]*y[0]+Q(5)*x[1]*y[1],x[0]*y[1]+x[1]*y[0]
rt5=(Q(0),Q(1)); s=(Q(0),Q(1,5)); two=(Q(2),Q(0)); z=(Q(0),Q(0)); one=(Q(1),Q(0)); x=mul(two,s); h=(x,s)
assert mul(rt5,rt5)==(Q(5),Q(0))
assert mul(rt5,s)==one
assert add(mul(x,x),mul(s,s))==one
phase_squared=(add(mul(x,x),(-mul(s,s)[0],-mul(s,s)[1])), add(mul(x,s),mul(s,x)))
assert phase_squared==((Q(3,5),Q(0)),(Q(4,5),Q(0)))

# Five-dimensional sign-corrected Coxeter restriction.
# Canonical shell model J(a)=(sum(a), a1,a2,a3,a4); zero-sum coordinate I=D*J.
def neg(x): return -x
def J(a): return (sum(a,Q(0)),)+tuple(a)
def D(z): return (-z[0],)+tuple(z[1:])
def C(z):return (z[4],z[0],z[1],z[2],z[3])
def R(z):return D(C(D(z)))
def cox(a): return (-sum(a,Q(0)),a[0],a[1],a[2])
def dot(x,y):return sum((a*b for a,b in zip(x,y)),Q(0))
def gram(a,b):return sum((x*y for x,y in zip(a,b)),Q(0))+sum(a,Q(0))*sum(b,Q(0))
basis=[tuple(Q(int(j==i)) for j in range(4)) for i in range(4)]
for a in basis:
    assert R(J(a))==J(cox(a))
    assert dot(J(a),J(a))==gram(a,a)
    assert dot(R(J(a)),R(J(a)))==gram(a,a)
for a in basis:
    for b in basis:
        assert dot(J(a),J(b))==gram(a,b)
        assert dot(R(J(a)),R(J(b)))==gram(a,b)
for j in range(5):
    e=tuple(Q(int(i==j)) for i in range(5))
    z=e
    for k in range(1,6):
        z=R(z)
        if k<5:assert z!=e
        else: assert z==e

# The chosen 5-cycle does not fix the distinguished parent coordinate.
assert R((Q(1),Q(0),Q(0),Q(0),Q(0))) != (Q(1),Q(0),Q(0),Q(0),Q(0))

# Two implicit Euler multipliers with rates 1 and 2 and time-step 1.
# Equality after 2 steps demands u=3 (lambda=1) AND u=4 (lambda=2).
assert Q(1, (1+1*1)**2) == Q(1,1+3*1)
assert Q(1, (1+1*2)**2) == Q(1,1+4*2)
assert Q(3)!=Q(4)

result={
 'status':'PASS exact test only, no Lean kernel',
 'cyclic_cover':{'carrier':'C10 -> C5', 'kernel':kernel,'section':'s(j)=6*j mod 10','hom_pairs_checked':100},
 'half_phase':{'scalar':'sqrt(5)/5','phase':'(2s,s)','square':'(3/5,4/5)','norm':1},
 'coxeter_finite_model':{'model':'Q^5','shell_embedding':'(sum(a),a1,a2,a3,a4)','action':'D C D','order':5,'tested':'basis pair Gram, all five standard basis orbits'},
 'implicit_two_rates':{'lambda_1_forces_u':3,'lambda_2_forces_u':4},
 'scope':'These tests do not establish a global operator on H_p, group isomorphism to generated Clifford subgroup, or constructive choice/full completeness.'
}
print(json.dumps(result,ensure_ascii=False,indent=2))
with open('/mnt/data/r51_work/CNNA_R188_PHASE_II_REV49D_PROVENANCE_CORRECTION_CANDIDATE/PHASE_II/RESEARCH_R51/EXACT_FINITE_TEST_RESULTS.json','w') as f:json.dump(result,f,ensure_ascii=False,indent=2)
