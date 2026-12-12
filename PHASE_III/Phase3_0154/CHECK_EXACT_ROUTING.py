"""Independent rational coordinate checks and symbolic packet routing.
The latter checks the spectator invariant and signs, not a second Lean build.
Forward address notation throughout.
"""
from fractions import Fraction as F
from itertools import product
from collections import Counter

LEFT='LRPLPRpLqPRpLPL'
RIGHT=LEFT.translate(str.maketrans('LRpq','RLqp'))
SIBLING='LPLpRPqLpRPLRqPRLqPRpLPR'

def step(x,g):
    a,b,c,u,v=x
    if g=='P': return a+(u-v)/6,b+u/3,c+v/3,-u,-v
    if g=='p': return -a,b+u/3,-c,-u,-v
    if g=='q': return -a,-b,c+v/3,-u,-v
    if g=='L': return -a,-b,-c,a+2*b+u,-v
    if g=='R': return -a,-b,-c,-u,-a+2*c+v
    raise ValueError(g)

def energy(x):
    a,b,c,u,v=x
    return a*a+b*b+c*c+(u*u+v*v+u*(a+2*b)+v*(-a+2*c))/6

def exterior(x):
    _,_,_,u,v=x
    return (19*(u*u+v*v)+2*u*v)/144

def trace(word,x):
    x=tuple(map(F,x)); out=[x]; en=energy(x)
    for g in word:
        x=step(x,g); assert energy(x)==en
        out.append(x)
    return out

def check_local():
    for word,src,tgt in [(LEFT,(1,0,0,0,0),(0,1,0,0,0)),(RIGHT,(1,0,0,0,0),(0,0,-1,0,0)),(SIBLING,(0,1,0,0,0),(0,0,-1,0,0))]:
        tr=trace(word,src)
        assert tr[-1]==tgt and all(exterior(x)>0 for x in tr[1:-1]) and exterior(tr[-1])==0
        assert trace(word[::-1],tgt)[-1]==src
        print('exact word',word,'length',len(word),'endpoint',tuple(map(str,tr[-1])),'max denominator',max(x.denominator for s in tr for x in s),'max exterior',max(map(exterior,tr)))

CUT={'P':'','p':'0','q':'1','L':'00','R':'10'}
ODD={w:tuple(CUT[g] for g,c in Counter(w).items() if c%2) for w in (LEFT,RIGHT)}

def path(a,b):
    j=0
    while j<min(len(a),len(b)) and a[j]==b[j]:j+=1
    return [a[:k] for k in range(len(a),j-1,-1)]+[b[:k] for k in range(j+1,len(b)+1)]

class Packet:
    def __init__(self,x):self.pos=list(x); self.sign=[1]*len(x);self.gates=0;self.spectators=0
    def edge(self,i,y):
        x=self.pos[i]
        if len(y)==len(x)+1 and y.startswith(x): a=x; child=y[-1]
        elif len(x)==len(y)+1 and x.startswith(y): a=y;child=x[-1]
        else: raise AssertionError((x,y))
        w=LEFT if child=='0' else RIGHT
        self.sign[i]*=1 if child=='0' else -1
        for j,z in enumerate(self.pos):
            if i==j:continue
            # No occupied strict ancestor of the active anchor and no other root/child mode.
            assert not a.startswith(z), (a,z)
            assert not (z.startswith(a) and len(z)<=len(a)+1), (a,z)
            # Contained in the cut -> +1; disjoint -> -1. No crossed case.
            neg=0
            for u in ODD[w]:
                k=a+u
                assert not (k.startswith(z) and k!=z), (k,z)
                neg^=not z.startswith(k)
            if neg:self.sign[j]*=-1
            self.spectators+=1
        self.pos[i]=y;self.gates+=1
        assert len(set(self.pos))==len(self.pos)
    def move(self,i,y):
        for z in path(self.pos[i],y)[1:]:self.edge(i,z)
    def fix_signs(self):
        # A binary sector at a target fixes it and negates other targets.
        for i,z in enumerate(self.pos):assert all(i==j or not w.startswith(z) for j,w in enumerate(self.pos))
        neg=[j for j,s in enumerate(self.sign) if s<0]; r=len(neg)
        for i in neg:
            for j in range(len(self.pos)):
                if j!=i:self.sign[j]*=-1
        if r%2:
            # One proper descendant cut is dark on all target modes.
            z=self.pos[0]+'0';assert all(not w.startswith(z) for w in self.pos)
            self.sign=[-s for s in self.sign]
        assert all(s==1 for s in self.sign)
        return r+(r%2)

def words(n):return [''.join(w) for w in product('01',repeat=n)]

def full(n,c):
    x=words(n); y=[c+w for w in x]; src=[w+'000' for w in x]; dst=[w+'11' for w in y]
    assert len(set(w[:-1] for w in src+dst))==2*len(x)
    a=Packet(x)
    for i,w in enumerate(src):a.move(i,w)
    for i,w in enumerate(dst):a.move(i,w)
    for i,w in enumerate(y):a.move(i,w)
    assert a.pos==y
    r=a.fix_signs(); length=15*a.gates+r
    bound=15*sum(len(path(u,v))-1+10 for u,v in zip(x,y))+len(x)+1
    assert length<=bound
    return len(x),length,bound,a.spectators

def dark(n,c):
    x=[w for w in words(n) if w[0]!=c];y=[c+w for w in x];a=Packet(x)
    for i,w in enumerate(x):a.move(i,w+'0')
    for i,w in enumerate(y):a.move(i,w+'0')
    for i,w in enumerate(y):a.move(i,w)
    assert a.pos==y
    r=a.fix_signs();length=15*a.gates+r
    bound=15*sum(len(path(u,v))-1+4 for u,v in zip(x,y))+len(x)+1
    assert length<=bound
    return len(x),length,bound,a.spectators

if __name__=='__main__':
    check_local();checks=0
    for n in range(8):
        for c in '01':
            z=full(n,c);checks+=z[-1];print('full',n,c,*z)
            if n:
                z=dark(n,c);checks+=z[-1];print('dark',n,c,*z)
    print('PASS spectator checks',checks)
