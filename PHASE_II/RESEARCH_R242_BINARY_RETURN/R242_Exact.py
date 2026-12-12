from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re
import sympy as S
D=Path(__file__).resolve().parent
count=0
for f in D.glob('*.lean'):
    for name,vs,expr in re.findall(r'^private theorem (r242_alg_\w+) \((.*?) : (?:TreeR QStar|QStar)\) : (.*?) :=$',f.read_text(),re.M):
        a,b=expr.split(' = '); symbols={v:S.Symbol(v) for v in vs.split()}
        cv=lambda x:S.sympify(x.replace('𝟙','1').replace('𝟘','0'),locals=symbols)
        assert S.expand(cv(a)-cv(b))==0,name
        count+=1
print('source polynomial identities',count)
def W(w):
    if not w:return F(0)
    m=next((i for i,c in enumerate(w) if c>=2),len(w))
    return (1 if w[0]==0 else -1)*(1-F(1,2**m)) if m else F(0)
def eta(w):return W(w)/4+(W(w[1:])/2 if w and w[0]==0 else 0)
def lift(q,w,C):
    value=C/(q-1)
    for i,c in enumerate(w):
        if any(x>=2 for x in w[:i]):break
        t=2*C*F(1,4*(q-1)*2**i)
        value+=((q-2)*t if c<2 else -2*t)*(1-F(1,q**(len(w)-i)))
    return value
fwd=ret=0
for q,k,C,l,mode,offset in [(4,1,F(1,2),F(1,6),W,F(1,6)),(6,2,F(5,16),F(1,4),eta,F(1,16))]:
    prefix=(0,)*k
    for n in range(6):
        for w in product(range(q),repeat=n):
            m=next((i for i,c in enumerate(w) if c>=2),n)
            assert mode(prefix+w)-mode(prefix)==C*(1-F(1,2**m))
            assert lift(q,w,C)==C*(1-F(1,2**m))+C/(q-1)*F(1,q**n)
            fwd+=1
    for n in range(13):
        for w in product(range(2),repeat=n):
            inside=n>=k and w[:k]==prefix
            v=lift(q,w[k:],C)-C/(q-1) if inside else F(0)
            err=v-l*mode(w)-offset
            e=F(1,2**n)
            if q==4:exp=-F(5,6)*e+F(1,6)*F(1,4**(n-1)) if inside else -e/6
            else:exp=-F(15,16)*e+F(1,16)*F(1,6**(n-2)) if inside else -F(3 if w and w[0]==0 else 1,16)*e
            assert err==exp and err*err<=e*e,(q,w,err,exp)
            ret+=1
    # Without the offset, the pure exterior all-ones ray tends to a nonzero constant.
    w=(1,)*10
    assert abs(-l*mode(w))>F(1,2**10)
print('EXACT forward',fwd,'return',ret,'two missing-gauge counterchecks')
