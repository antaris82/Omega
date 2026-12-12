from pathlib import Path
from fractions import Fraction as F
import re,sympy as s
D=Path(__file__).resolve().parent
src=(D/'R235_ResponseNonperiodic.lean').read_text()
rows=re.findall(r'^private theorem r235_alg_(\w+)(?: \((.*?) : (?:TreeR QStar|TreeZ)\))? : (.*?) = (.*?) :=$',src,re.M)
assert len(rows)==6,len(rows)
for name,vs,l,r in rows:
    env={v:s.Symbol(v) for v in vs.split()}
    def parse(t):return s.sympify(t.replace('(𝟙 : TreeR QStar)','1').replace('𝟙','1').replace('𝟘','0'),locals=env)
    assert s.expand(parse(l)-parse(r))==0,name
# Independent exact iteration in Q[sqrt(-7)], no trace recurrence in multiplication.
a,b=F(1),F(0);prev,cur=2,-3
for n in range(101):
    assert a*2**(n+1)==prev
    assert a*a+7*b*b==1
    if n:assert prev%2==1 and a!=1
    a,b=F(-3,4)*a-F(7,4)*b,F(1,4)*a-F(3,4)*b
    prev,cur=cur,-3*cur-4*prev
# Incorrect recurrence and wrong cosine are rejected on the first nonmatching step.
assert -3*(-3)-3*2 != 2
assert F(-1,2)*4 != -3
print('PASS: 6 exact source identities; independent quadratic-algebra powers n=0..100; two model counterchecks (not kernel evidence)')
