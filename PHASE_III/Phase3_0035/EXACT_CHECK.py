from fractions import Fraction as Q
from itertools import product

checks = 0
def check(p):
    global checks
    assert p
    checks += 1

# Finite coefficient-energy model: weights are positive decreasing rationals.
# No claim of executing the Lean Omega carrier or establishing its existence by tests.
for p in (2,3,7,19):
    for C in (Q(1), Q(3,5), Q(17,9)):
        m=8
        w=[C/Q((p+i)*(p+i+1)) for i in range(2*m+1)]
        for bits in product((False,True),repeat=m):
            # Relative sign masks suffice for squared distances.
            v=[4*(w[2*i]+w[2*i+1]) if bits[i] else Q(0) for i in range(m)]
            dist=sum(v)
            for i in range(m):
                if bits[i]: check(dist>=w[2*i])
            for r in range(m+1):
                k=0
                while Q(1,2**k)>=w[2*r]: k+=1
                radius=Q(1,2**k)
                agree=not any(bits[:r])
                check(not (dist<=radius) or agree)
                if agree: check(dist<=4*sum(w[2*r:2*m]))
                # One vector with even coordinates 1, all others 0 on this prefix.
                check((4*sum(bits[:r])<=1)==agree)
                # Weighted tail upper bound from the telescoping model.
                check(4*sum(w[2*r:2*m])<=4*C/Q(p+2*r))
        # Distinguishing radius for every finite prefix; not one uniform radius for all bits.
        for r in range(m): check(w[2*r]>w[2*r+2]>0)
# Binary coding preserves prefixes of labels; third letter is excluded from that image.
for m in range(7):
    labels={tuple(int(b) for b in a) for a in product((False,True),repeat=m)}
    check(len(labels)==2**m)
    if m: check((2,)*m not in labels)
    for a in labels:
        for b in labels:
            for r in range(m+1): check((a[:r]==b[:r])==all(a[i]==b[i] for i in range(r)))
# A two-dimensional coordinate example: one missing component of the test vector loses a bit.
check(4*(Q(0)**2+Q(0)**2)==0)
print(f'PASS {checks} exact rational finite-model assertions')
