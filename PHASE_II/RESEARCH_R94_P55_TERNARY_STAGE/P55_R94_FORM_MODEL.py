from fractions import Fraction as Q

def level(n):
    a = Q(1,8) / 2**n
    b = -2*a
    return 2**n * (2*a*a+b*b) * (Q(1,3**(n+1))+Q(2,3))

def level_closed(n):
    return Q(1,16*2**n)+Q(1,32*6**n)

def tail_closed(n):
    return Q(1,8*2**n)+Q(3,80*6**n)

for n in range(80):
    assert level(n)==level_closed(n)
    assert tail_closed(n)-tail_closed(n+1)==level_closed(n)
    assert tail_closed(n) <= Q(1,4*2**n)
for i in range(20):
    for j in range(i,60):
        assert sum((level(m) for m in range(i,j)),Q(0)) == tail_closed(i)-tail_closed(j)
assert tail_closed(0)==Q(13,80)
print('EXAKT PASS: Form-Schicht, Form-Tail, rationale Trunkierungs-Summen; no Lean validation')
