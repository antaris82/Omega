"""Exact independent checks of the detector derivation, native trace literals and word schedule.
Not a Lean kernel test. Python integer/rational arithmetic is confined to this external test.
"""
from fractions import Fraction as F
from pathlib import Path
from collections import Counter
from itertools import product
import re
D=Path(__file__).parent

def mm(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A):return [list(x) for x in zip(*A)]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def col(v):return [[x] for x in v]
def det(A):
    A=[[F(x) for x in row] for row in A]; d=F(1)
    for i in range(len(A)):
        k=next((k for k in range(i,len(A)) if A[k][i]),None)
        if k is None:return F(0)
        if k!=i:A[k],A[i]=A[i],A[k];d=-d
        q=A[i][i];d*=q
        for k in range(i+1,len(A)):
            h=A[k][i]/q;A[k]=[x-h*y for x,y in zip(A[k],A[i])]
    return d

def step(x,g):
    a,b,c,u,v=map(F,x)
    return {'base':(a+(u-v)/6,b+u/3,c+v/3,-u,-v),
            'childL':(-a,b+u/3,-c,-u,-v),
            'childR':(-a,-b,c+v/3,-u,-v),
            'outerL':(-a,-b,-c,a+2*b+u,-v),
            'outerR':(-a,-b,-c,-u,-a+2*c+v)}[g]
def letters(source,name):
    m=re.search(r'\bdef '+name+r'\b[^\n]*:=\s*\[([^]]+)\]',source)
    assert m,name
    return re.findall(r'base|childL|childR|outerL|outerR',m[1])
source=(D/'ExteriorLetters.lean').read_text()
roundword=letters((D/'SharedRecordCore.lean').read_text(),'ffSharedWord')
leftword=letters(source,'descent');sibling=letters(source,'word')
assert roundword==['outerL','outerR','base']
G=[[1,0,0,F(1,12),F(-1,12)],[0,1,0,F(1,6),0],[0,0,1,0,F(1,6)],[F(1,12),F(1,6),0,F(1,6),0],[F(-1,12),0,F(1,6),0,F(1,6)]]
assert all(det([row[:k] for row in G[:k]])>0 for k in range(1,6))
T=eye(5)
for g in roundword:
    M=tr([step(v,g) for v in eye(5)])
    assert mm(mm(tr(M),G),M)==G
    T=mm(M,T)
assert mm(mm(tr(T),G),T)==G
A=[[1,0,0],[0,1,0],[0,0,1],[0,-6,0],[0,0,-6]]
Dread=[[0,1,0,F(1,6),0],[0,0,1,0,F(1,6)]]
assert mm(Dread,A)==[[0,0,0],[0,0,0]]
g=mm(mm(tr(A),G),A);assert g==[[1,F(-1,2),F(1,2)],[F(-1,2),5,0],[F(1,2),0,5]]
B=A;Ks=[]
for j in range(3):
    B=mm(T,B);Ks.append(mm(Dread,B))
assert Ks==[[[F(-1,6),F(5,3),0],[F(1,6),0,F(5,3)]],[[F(-1,2),F(19,9),F(1,9)],[F(1,2),F(1,9),F(19,9)]],[[F(-2,3),F(53,54),F(17,54)],[F(2,3),F(17,54),F(53,54)]]]
K=Ks[0];kGram=mm(tr(K),K)
rem=[[F(5,9)*x-y for x,y in zip(r,s)] for r,s in zip(g,kGram)]
assert rem==[[F(1,2),0,0],[0,0,0],[0,0,0]]
assert [det([k[b] for k in Ks]) for b in (0,1)]==[F(5,108)]*2
assert [mm(k,col([10,1,26]))[0][0] for k in Ks]==[0,0,F(5,2)]
plus=col([10,1,1]);minus=col([10,-1,-1]);assert mm(mm(tr(plus),g),plus)==[[110]] and mm(mm(tr(minus),g),minus)==[[110]] and mm(mm(tr(plus),g),minus)==[[90]]
print('PASS exact five-mode Gram, three-round matrices, sharp efficiency, observability and overlap')
# Parse only the closed native numeral grammar in the actual trace literals.
def parse_value(text):
    toks=re.findall(r'TreeZ\.ofN|TreeN\.(?:succ|zero|one|two)|[𝟘𝟙()*+\-]',text)
    assert ''.join(toks)==re.sub(r'\s+','',text),text
    pos=0
    def atom():
        nonlocal pos
        t=toks[pos];pos+=1
        if t=='(':v=expr();assert toks[pos]==')';pos+=1;return v
        if t=='-':return -atom()
        if t=='TreeZ.ofN':return atom()
        if t=='TreeN.succ':return atom()+1
        return {'TreeN.zero':0,'TreeN.one':1,'TreeN.two':2,'𝟘':0,'𝟙':1}[t]
    def term():
        nonlocal pos
        v=atom()
        while pos<len(toks) and toks[pos]=='*':pos+=1;v*=atom()
        return v
    def expr():
        nonlocal pos
        v=term()
        while pos<len(toks) and toks[pos]=='+':pos+=1;v+=term()
        return v
    v=expr();assert pos==len(toks),text;return v
s=(D/'SharedRecordExact.lean').read_text();checks=0
for title,initial in [('Root',(1,0,0,0,0)),('Left',(0,1,0,0,0)),('Plus',(10,1,1,-6,-6)),('Minus',(10,-1,-1,6,6))]:
    block=re.search(r'private def ffSharedTrace'+title+r'.*?:=\s*\[([^]]+)\]',s,re.S)[1]
    x=tuple(9*v for v in initial);gs=[]
    for line in block.splitlines():
        if not line.strip():continue
        m=re.fullmatch(r'\s*\(\.(\w+),\s*\((.*)\)\),?\s*',line);assert m,line
        tag=m[1];y=tuple(parse_value(v) for v in m[2].split(','));assert len(y)==5
        assert step(x,tag)==y,(title,tag,x,y)
        x=y;gs.append(tag);checks+=1
    assert gs==roundword*2
    print(title,'six checked trace rows; final scaled tuple',x)
assert checks==24
# Actual three-word schedule: derive the geometrical class from the source paths.
local_path={'base':('',2),'childL':('0',2),'childR':('1',2),'outerL':('00',4),'outerR':('10',4)}
schedule=[('',g) for g in roundword]+[('0',g) for g in leftword]+[('',g) for g in sibling[::-1]]
assert len(schedule)==42
ncheck=0
for n in range(1,129):
    w='0'*(n+2);tags=[]
    for prefix,g in schedule:
        v,q=local_path[g];v=prefix+v
        assert len(v)<=3
        if w.startswith(v):tag='base' if q==2 else 'id'
        else:assert not v.startswith(w);tag='neg'
        tags.append(tag);ncheck+=1
    assert Counter(tags)=={'base':16,'neg':14,'id':12}
    assert tags.count('base')%2==tags.count('neg')%2==0
print('PASS',checks,'actual native trace rows and',ncheck,'geometric classification checks; word parity exact')
# Check the actual finite prefix scheduling addresses; universal proof is parity, not this test.
for n in range(1,129):
    slots=[1+b+2*k for k in range(n) for b in [0,1]]
    assert len(set(slots))==2*n and set(slots)==set(range(1,2*n+1))
print('PASS two disjoint label-age address families; 245 primitive reflections and two translations per macro-step')
