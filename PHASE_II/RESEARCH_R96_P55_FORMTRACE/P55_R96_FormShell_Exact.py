#!/usr/bin/env python3
from fractions import Fraction as F

def form_shell(m):
    # 2^m nodes; at each node amplitudes (+t,+t,-2t), t=2^-(m+3).
    t=F(1,2**(m+3))
    amp_sq=6*t*t
    base=F(2**m,3**(m+1))*amp_sq
    primitive=F(2**m)*F(2,3)*amp_sq
    assert primitive == F(1,16*2**m)
    assert base == F(1,32*6**m)
    return base+primitive

def tail_closed(N):
    return F(1,8*2**N)+F(3,80*6**N)
assert tail_closed(0)==F(13,80)
for N in range(140):
    assert form_shell(N) == F(1,16*2**N)+F(1,32*6**N)
    assert tail_closed(N)-tail_closed(N+1)==form_shell(N)
    assert tail_closed(N) <= F(13,80*2**N) <= F(1,2**N)
    for J in [N,N+1,N+2,N+9]:
        assert sum((form_shell(m) for m in range(N,J)),F(0)) == tail_closed(N)-tail_closed(J)
print('EXACT PASS 140 shells, finite geometric tails; proof of Form orthogonality in actual FinPot remains OPEN')
