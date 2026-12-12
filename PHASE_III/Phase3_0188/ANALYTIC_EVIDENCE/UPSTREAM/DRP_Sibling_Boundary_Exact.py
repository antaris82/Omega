from fractions import Fraction as Q
from itertools import product
import runpy
from pathlib import Path
m = runpy.run_path(str(Path(__file__).with_name('DRP_Sibling_Boxes_Exact.py')))
word, left, energy = m['word'], m['left'], m['energy']
u = tuple(map(Q,(0,1,0,0,0)))
v = tuple(map(Q,(0,0,1,0,0)))
rows = {}
for n in range(4):
    for w in product('RPL', repeat=n):
        row = left(word(w,u)), left(word(w,v))
        assert all(isinstance(a,Q) for a in row)
        rows[''.join(w)] = row
assert len(rows) == 40
assert {w:r for w,r in rows.items() if r[1]} == {'RPL':(Q(2,3),-Q(1,18))}
A, negB = rows['RPL']; B = -negB
assert A*A+B*B == Q(145,324)
assert 2*A*B == Q(2,27)
assert 4*A*A*B*B/(A*A+B*B) == Q(16,1305)
assert (A*A+B*B)**2/(A*A+B*B) == Q(145,324)
checks = 0
for a,b in product([Q(i,7) for i in range(-7,8)], repeat=2):
    Ep, Em = (A*a-B*b)**2,(A*a+B*b)**2
    I = a*a+b*b
    assert abs(Ep-Em) <= Q(2,27)*I
    assert Ep <= Q(145,324)*I and Em <= Q(145,324)*I
    assert (A*A+B*B)*I-Ep == (B*a+A*b)**2
    assert Ep-Em == -4*A*B*a*b
    for z in (Q(0), Q(1,9),Q(-1,5),(Ep+Em)/2):
        assert max(abs(Ep-z),abs(Em-z)) >= abs(Ep-Em)/2
    checks += 1
assert ((A-B)**2-(A+B)**2)==-Q(4,27)
print('PASS 40 exact word rows (length <= 3), including all 13 length <= 2; only chronological RPL has nonzero right-to-left coefficient.')
print(f'PASS {checks} exact rational source pairs for capture, contrast, minimax inequalities; these are finite coordinate checks.')
