from fractions import Fraction as Q
from itertools import product
from collections import Counter

checks = Counter()
def verify(kind, condition):
    assert condition, kind
    checks[kind] += 1

def tilt(e, a, b):
    return (1-e)*a*a+(1+e)*b*b

def path(t):
    return (1-t*t)/(1+t*t), 2*t/(1+t*t)

for n in range(1,21):
    e=Q(1,2**n)
    for j in range(65):
        a,b=path(Q(j,64))
        verify('unit_path',a*a+b*b==1)
        for s in (-1,1):
            c=s*e
            v=tilt(c,a,b)
            verify('tilt_identity', v==(1-c)+2*c*b*b)
            verify('uniform_energy_error', abs(v-1)<=e)
            floor=1-e
            wrong=b*b if s==1 else a*a
            verify('variational_residual',v-floor==2*e*wrong)
            for k in (0,1,2,4):
                eta=e*k/2
                verify('certified_margin',(v<=floor+eta)==(wrong<=eta/(2*e)))
        verify('zero_tilt_degeneracy',tilt(Q(0),a,b)==1)
    # Distinct minimising rays at both signs, equal unperturbed limit.
    verify('opposite_minimizers',tilt(e,1,0)==1-e and tilt(-e,0,1)==1-e)
    verify('wrong_axis_near_optimal',tilt(e,0,1)==1-e+2*e)
    # Nearby rational path points remain unit vectors.
    for sign in (-1,1):
        a,b=path(Q(1,2)+sign*e/2)
        verify('rational_path',a*a+b*b==1)
    # At t=1 both coordinate magnitudes need not be equal; no claim about that crossing.
for a,b,c in product(range(-4,5), repeat=3):
    a,b,c=Q(a,5),Q(b,7),Q(c,9)
    verify('interface_triangle',abs(a-c)<=abs(a-b)+abs(b-c))
for m in (1,2,4,8,16,32,64,128):
    pts=[path(Q(j,m)) for j in range(m+1)]
    labels=[a*a>b*b for a,b in pts]
    verify('finite_mesh_flip',any(x!=y for x,y in zip(labels,labels[1:])))
    for (a,b),(c,d) in zip(pts,pts[1:]):
        verify('adjacent_energy_bound',max(abs(a*a-c*c),abs(b*b-d*d))<=Q(8,m))
# A coarsening fibre cannot distinguish equal moments: overall-sign symmetrisation
# also equalises the first moments while preserving occupancy.
axis=[(Q(1),Q(0)),(Q(0),Q(1))]
coh=[(Q(3,5),Q(4,5)),(Q(3,5),Q(-4,5)),(Q(4,5),Q(3,5)),(Q(4,5),Q(-3,5))]
axis=[(s*a,s*b) for a,b in axis for s in (-1,1)]
coh=[(s*a,s*b) for a,b in coh for s in (-1,1)]
def av(xs,f): return sum(f(a,b) for a,b in xs)/len(xs)
for f in [lambda a,b:a,lambda a,b:b,lambda a,b:a*a,lambda a,b:b*b,lambda a,b:a*b]:
    verify('equal_moments',av(axis,f)==av(coh,f))
verify('occupancy_not_factorable',av(axis,lambda a,b:int(a!=0)+int(b!=0))==1 and av(coh,lambda a,b:int(a!=0)+int(b!=0))==2)
for name,count in sorted(checks.items()): print(f'{name}: {count} PASS')
print('TOTAL',sum(checks.values()),'PASS (exact rational coordinate tests; no Lean or physical claims)')
