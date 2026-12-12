"""Exact finite radial model, NOT an Omega or Lean proof."""
from fractions import Fraction as Q
cases=0
for q in range(1,9):
    for H in range(1,21):
        p=[Q(H-d,H) if q==1 else (Q(1,q**d)-Q(1,q**H))/(1-Q(1,q**H)) for d in range(H+1)]
        assert p[0]==1 and p[-1]==0
        g=sum(q**d*(p[d]-p[d-1])**2 for d in range(1,H+1))
        expected=Q(1,H) if q==1 else Q(q-1)/(1-Q(1,q**H))
        assert g==expected
        t=1/(1+g)
        residual=(1-t)**2+sum(q**d*(t*(p[d]-p[d-1]))**2 for d in range(1,H+1))
        assert residual==g/(1+g)
        if q==1:
            assert residual==Q(1,H+1)
        else:
            gap=residual-Q(q-1,q)
            assert gap==Q(q-1)*Q(1,q**H)/(q*(q-Q(1,q**H)))
            assert 0<=gap<=Q(1,q**H)
        cases+=1
print(f'PASS: {cases} exact finite radial cases (q=1..8, H=1..20), including incoming unit edge; not an Omega proof.')
