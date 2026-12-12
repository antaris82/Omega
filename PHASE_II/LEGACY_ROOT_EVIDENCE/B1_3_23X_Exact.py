"""Independent exact Q-valued matrix controls. Not part of the Lean NumberFoundation."""
import sympy as sp

D = 5
E = sp.eye(D)

def inc(i):
    return E[:,i+1] - E[:,0]

def sums(xs):
    return sum(xs, sp.zeros(D, 1))

def R(indices):
    return sum((inc(i)*inc(i).T for i in indices), sp.zeros(D))

def P(indices):
    u = sums(E[:,i+1] for i in indices)
    return sum((E[:,i+1]*E[:,i+1].T for i in indices),sp.zeros(D))-u*u.T/len(indices)

for b in (1,2,3):
    old=list(range(b)); new=b; current=old+[new]
    m=sums(E[:,i+1] for i in old)/b
    w=E[:,new+1]-m
    ell=sums(inc(i) for i in current)/(b+1)
    p=inc(new)-ell
    rate=sp.Rational(b,b+1)
    C=R(current)*R(old)-R(old)*R(current)
    delta=P(current)-P(old)
    assert delta==rate*w*w.T
    assert p==rate*w
    assert C==(b+1)*(p*ell.T-ell*p.T)
    for i in range(4):
        for j in range(4):
            assert C[i+1,j+1]==b*(w[i+1]*m[j+1]-m[i+1]*w[j+1])
    assert delta.rank()==1
    assert C.rank()==2
    assert (p*ell.T+ell*p.T).rank()==2
    print('S%d -> S%d: effective PASS; historical PASS; stage projection PASS; ranks 1/2 PASS'%(b,b+1))

full_ell=sums(inc(i) for i in range(4))/4
for b in (1,2):
    ell=sums(inc(i) for i in range(b+1))/(b+1)
    p=inc(b)-ell
    mix=p*ell.T+ell*p.T
    full_p=inc(b)-full_ell
    full_mix=full_p*full_ell.T+full_ell*full_p.T
    assert mix != full_mix
    print('S%d -> S%d: stage-mixed ≠ final-4 mixed (countercontrol PASS)'%(b,b+1))
