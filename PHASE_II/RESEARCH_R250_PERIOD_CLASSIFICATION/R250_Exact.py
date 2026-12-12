from fractions import Fraction as F
from math import gcd
from pathlib import Path
import re
import sympy as S

# Independent model of the subtractive Bezout induction; not a Lean execution.
def bezout(a,b):
    assert a>=0 and b>=0 and gcd(a,b)==1
    if a==0: return 0,1
    if b==0: return 1,0
    if a>=b:
        u,v=bezout(a-b,b); return u,v-u
    u,v=bezout(a,b-a); return u-v,v

nbez=0
for a in range(61):
    for b in range(61):
        if gcd(a,b)==1:
            u,v=bezout(a,b); assert a*u+b*v==1; nbez+=1

n=0; rec=0; exceptions=[]
for p in range(2,15):
    for q in range(p+1,31):
        for k in range(1,11):
            l=F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
            t=4*l-2
            assert 0<l<F(1,p+1) and -2<t<F(-2,3)
            assert (t.denominator==1)==(l==F(1,4))==((p,q,k)==(2,6,2))
            if t.denominator==1:
                exceptions.append((p,q,k)); continue
            a,b=t.numerator,t.denominator
            assert gcd(a,b)==1
            # Trace polynomials S_n = b^n (z^n + z^-n).
            x,y=2,a
            for j in range(1,21):
                assert gcd(y,b)==1 and y!=2*b**j
                x,y=y,a*y-b*b*x; rec+=1
            n+=1
assert exceptions==[(2,6,2)]

T=S.Matrix([[-S.Rational(1,2),-S.sqrt(3)/2],[S.sqrt(3)/2,-S.Rational(1,2)]])
G=S.diag(T,-1,1)
assert T**3==S.eye(2) and all(T**j!=S.eye(2) for j in (1,2))
assert G**6==S.eye(4) and all(G**j!=S.eye(4) for j in range(1,6))

# Parse the actual polynomial certificate expressions, not copies of them.
vs=S.symbols('a b c d e f g h')
def parse_cert(s):
    tokens=re.findall(r'PE\.var|PE\.one|PE\.zero|TreeN\.succ|TreeN\.zero|TreeN\.one|[()+*\-]',s)
    pos=0
    def take(x):
        nonlocal pos
        assert tokens[pos]==x,(pos,tokens)
        pos+=1
    def idx():
        nonlocal pos
        t=tokens[pos];pos+=1
        if t=='TreeN.zero':return 0
        if t=='TreeN.one':return 1
        assert t=='(',t
        take('TreeN.succ'); i=idx();take(')');return 1+i
    def atom():
        nonlocal pos
        t=tokens[pos];pos+=1
        if t=='(':v=expr();take(')');return v
        if t=='-':return -atom()
        if t=='PE.var':return vs[idx()]
        if t=='PE.one':return S.Integer(1)
        if t=='PE.zero':return S.Integer(0)
        raise ValueError(t)
    def mul():
        v=atom()
        while pos<len(tokens) and tokens[pos]=='*':take('*');v*=atom()
        return v
    def expr():
        v=mul()
        while pos<len(tokens) and tokens[pos]=='+':take('+');v+=mul()
        return v
    a=atom();b=atom();assert pos==len(tokens),(pos,tokens)
    assert S.expand(a-b)==0,(a,b)
ncert=0
for f in Path(__file__).parent.glob('R250_*.lean'):
    for cert in re.findall(r': polyCheck\s+(.*?)\s*= true := by decide \+kernel',f.read_text(),re.S):
        parse_cert(cert); ncert+=1
assert ncert==5
print(f'EXACT: {nbez} Bezout inputs; {n+len(exceptions)} parameter triples; {rec} trace recurrence steps; 2 order models; {ncert} source certificates.')
