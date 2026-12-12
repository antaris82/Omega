from pathlib import Path
import re
import sympy as s
src=Path(__file__).with_name('R229_SpectralProjectors.lean').read_text()
# Parse the actual PolyId syntax, not a second copy of the asserted identities.
class Parser:
    def __init__(self,t):
        self.t=re.findall(r'PE\.(?:zero|one|var)|TreeN\.(?:zero|one|succ)|[()+*\-]',t);self.i=0
    def take(self):
        r=self.t[self.i];self.i+=1;return r
    def idx(self):
        x=self.take()
        if x=='(':
            k=self.idx();assert self.take()==')';return k
        if x=='TreeN.zero':return 0
        if x=='TreeN.one':return 1
        assert x=='TreeN.succ';return 1+self.idx()
    def atom(self):
        x=self.take()
        if x=='-':return -self.atom()
        if x=='(':
            a=self.add();assert self.take()==')';return a
        if x=='PE.zero':return s.Integer(0)
        if x=='PE.one':return s.Integer(1)
        assert x=='PE.var',x
        return s.Symbol('x'+str(self.idx()))
    def mul(self):
        a=self.atom()
        while self.i<len(self.t) and self.t[self.i]=='*':self.take();a*=self.atom()
        return a
    def add(self):
        a=self.mul()
        while self.i<len(self.t) and self.t[self.i]=='+':self.take();a+=self.mul()
        return a
    def two(self):
        a=self.add();b=self.add();assert self.i==len(self.t);return a,b
rows=re.findall(r'^private theorem (r229_cert_\w+) : polyCheck (.*?) = true := by decide \+kernel$',src,re.M)
assert len(rows)==26,len(rows)
for name,body in rows:
    a,b=Parser(body).two()
    assert s.expand(a-b)==0,name
# A genuinely wrong coefficient must be rejected.
a,b=Parser(rows[1][1]).two();assert s.expand(a-(b+1))!=0
# Algebraic test of the proposed projector construction: universal variable modulo cubic.
x=s.symbols('x');l=s.Rational(1,8);n=1/(l*(1-l));m=x*(x-1)*(x-l)
E=[1-(1+l)*n*(1-l)*x+n*(1-l)*x*x,n*x-n*x*x,-n*l*l*x+n*l*x*x]
for i,f in enumerate(E):
    assert s.rem(f*f-f,m,x)==0
    assert s.rem((x-[0,l,1][i])*f,m,x)==0
    for j,g in enumerate(E):
        if i!=j:assert s.rem(f*g,m,x)==0
assert s.expand(sum(E)-1)==0
assert s.expand(l*E[1]+E[2]-x)==0
assert [tuple(f.subs(x,v) for f in E) for v in [0,l,1]]==[(1,0,0),(0,1,0),(0,0,1)]
print('EXACT PASS:',len(rows),'source polynomial identities; negative control; projector algebra modulo cubic (not a rank-one test)')
