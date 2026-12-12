from fractions import Fraction as F
from random import Random
from itertools import product

checks = 0

def ck(b):
    global checks
    assert b
    checks += 1

# Direct interval pair reference versus source-style left + width recurrence.
def run(f, depth=20):
    L, R = F(0), F(1)
    l = F(0)
    intervals = [(L,R)]
    h = f(L) != f(R)
    for n in range(depth):
        mid = (L+R)/2
        if f(L) == f(mid):
            L1,R1=mid,R
        else:
            L1,R1=L,mid
        e = F(1,2**(n+1))
        lm = l+e
        l = lm if f(l)==f(lm) else l
        ck((l,l+e)==(L1,R1))
        ck(L<=L1<=R1<=R)
        ck(R1-L1==e)
        ck(0<=L1<=R1<=1)
        if h: ck(f(L1)!=f(R1))
        intervals.append((L1,R1));L,R=L1,R1
    for k,(a,b) in enumerate(intervals):
        for c,d in intervals[k:]:
            ck(a<=c<=d<=b)
            ck(abs(c-L)<=F(1,2**k))
    return intervals

for q in [F(i,17) for i in range(1,17)]+[F(1,2),F(1,1024),F(1023,1024)]:
    for f in (lambda x,q=q:x<q,lambda x,q=q:x<=q):
        I=run(f)
        for n,(l,r) in enumerate(I):
            ck(l<=q<=r)
            ck(abs(q-l)<=F(1,2**n))
            ck(abs(q-r)<=F(1,2**n))
# All Boolean assignments on a grid; piecewise rational readout, endpoints can agree.
for pattern in product((False,True),repeat=5):
    run(lambda x,p=pattern:p[min(4,int(4*x))],12)
# Constant controls and arbitrary fixed seed rational readouts.
rng=Random(332)
for v in (False,True): run(lambda x,v=v:v,12)
for _ in range(40):
    pattern=[rng.choice([False,True]) for _ in range(17)]
    run(lambda x,p=pattern:p[min(16,int(16*x))],12)
# Unit interval reparametrization is nonexpanding, including zero and one.
for a in [F(i,12) for i in range(13)]:
    for x in [F(i,11) for i in range(12)]:
        for y in [F(i,11) for i in range(12)]:
            ck(0<=a*x<=1)
            ck(abs(a*x-a*y)<=abs(x-y))
# Sharp witness distance; threshold 4 cannot force equality.
for s,t in product((-1,1),repeat=2):
    d=(s-t)**2
    ck(d in (0,4));ck((d<=1)==(s==t))
ck((-1-1)**2==4)
# Outside-unit scale must not be used in the nonexpansion proof.
ck(abs(2*F(1,2)-2*F(0))>F(1,2))
print(f'PASS {checks} exact rational finite-model assertions')
