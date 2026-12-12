from fractions import Fraction as Q
from itertools import product
# Uniform cylinder mass, not a physical rest preparation law.
# Full interval enclosures; strict certificates. All endpoints are rational.
checks=0
for n in range(1,8):
    N=2**n; h=Q(1,N)
    for i in range(2*N+1):
        w=Q(i,2*N)
        for delta in [Q(0),h/4,h,2*h]:
            for b in [w-delta,w,w+delta]:
                lo=max(Q(0),b-delta); hi=min(Q(1),b+delta)
                assert lo<=w<=hi
                L=R=U=0
                for j in range(N):
                    qlo=j*h;qhi=(j+1)*h
                    if qhi<lo:
                        L+=1;assert qhi<w
                    elif hi<qlo:
                        R+=1;assert w<qlo
                    else: U+=1
                l,r,u=L*h,R*h,U*h
                assert l+r+u==1
                assert 0<=w-l<=2*delta+h
                assert 0<=1-w-r<=2*delta+h
                # width of undecided enclosure is at most 2 delta + 2 h
                assert u<=min(Q(1),2*delta+2*h)
                checks+=1
print('PASS',checks,'exact enclosure and cylinder mass cases')
# Delayed first hit: identical finite prefixes, distinct exact global values.
# markovSeq p m = eps(first hit) if it has occurred, else 0.
checks=0
for N in range(1,70):
    for delay in range(N+1,N+40):
        silent=[Q(0)]*(N+1)
        late=[Q(0) if m<delay else Q(1,2**delay) for m in range(N+1)]
        assert silent==late and Q(1,2**delay)>0
        assert Q(1,2**delay)<Q(1,2**N)
        checks+=1
print('PASS',checks,'finite-prefix indistinguishability cases')
# Boolean truth vs probability on two-point algebra: every measure is consistent,
# but two-valued evaluations select one atom and cannot equal a nontrivial measure.
for a,b in product(range(1,16),repeat=2):
    w=Q(a*a,a*a+b*b); assert 0<w<1 and w+(1-w)==1
    assert w not in (0,1)
print('PASS 225 normalized nonexclusive weight checks')
