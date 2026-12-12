from fractions import Fraction as Q
from random import Random

rng=Random(114273)
checks=0
for q in range(2, 12):
    for _ in range(850):
        center=Q(rng.randrange(-9,10),rng.randrange(1,13))
        children=[Q(rng.randrange(-8,9),rng.randrange(1,11)) for _ in range(q)]
        parent=(q+1)*center-sum(children)
        t=Q(rng.randrange(-7,8),rng.randrange(1,12))
        unselected=[center]*rng.randrange(1,10)
        drops=[parent-center] + [center-child for child in children]
        moved_drops=[-t]+[t]*q
        energy_before=sum(x*x for x in drops)
        energy_after=sum((x+y)**2 for x,y in zip(drops,moved_drops))
        expected=t*t*(q+1)
        assert drops[0] == sum(drops[1:]); checks+=1
        assert energy_after-energy_before==expected; checks+=1
        assert sum(x*y for x,y in zip(drops,moved_drops)) == 0; checks+=1
        assert sum(y*y for y in moved_drops)==expected; checks+=1
        assert all((c+t)-(center+t)==0 for c in unselected);checks+=1
        assert all((center+t)-t==center for _ in unselected);checks+=1
        assert all((parent-(center+t))==drops[0]-t for _ in [0]);checks+=1
        assert all((center+t)-child==drops[i+1]+t for i,child in enumerate(children));checks+=1
        if t != 0:
            assert (center+t)!=center
            checks+=1
        # No full-End trace is preserved: the omitted constant components move by t.
        assert all((c+t)-c==t for c in unselected);checks+=1

# counterexample: if Kirchhoff fails, the exact gap has a nonvanishing cross term
p=Q(2);c=Q(0);children=[Q(0),Q(0)];t=Q(1)
drops=[p-c]+[c-x for x in children];vd=[-t,t,t]
assert sum((x+y)**2 for x,y in zip(drops,vd))-sum(x*x for x in drops) != Q(3)
checks+=1
print(f'R114 independent exact Fraction comparisons: {checks} PASS')
