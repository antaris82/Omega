from fractions import Fraction as F

ALPHABET=6
Z=F(0)
def accum(dst,k,v):
    if v:
        dst[k]=dst.get(k,Z)+v
        if not dst[k]: del dst[k]

def combine(a,b,k=1):
    out=dict(a)
    for i,c in b.items(): accum(out,i,k*c)
    return out

class Tail:
    def __init__(self,v):
        self.out={2:v} if v else {}
    def moment(self,b):
        return sum((c*F(max(b,t),max(b,t)-1) for t,c in self.out.items()),Z)
    def project_inplace(self,b,inc):
        res={t:c for t,c in self.out.items() if t<b}
        accum(res,b,inc-sum(res.values(),Z))
        return res
    def dot(self,t):
        return sum((c*d*F(max(j,k),max(j,k)-1) for j,c in self.out.items()
            for k,d in t.out.items()),Z)

def cone(a,b,w):
    return w[:len(a)]==a and all(i<b for i in w[len(a):])

class Field:
    def __init__(self, internal, seed):
        self.internal=internal
        self.inc={}
        self.tails={}
        for w in internal:
            self.inc[w]=haar(seed,w)
            for i in range(ALPHABET):
                v=w+(i,)
                if v not in internal: self.tails[v]=Tail(haar(seed,v))
    def eval_moment(self,w,b):
        if w in self.tails:
            t=self.tails[w]
            return t.moment(b)
        return self.inc[w]+sum((self.eval_moment(w+(i,),b) for i in range(b)),Z)/b
    def apply(self,a,b,reflect=False):
        assert a in self.internal
        def step(w,inc):
            if w in self.tails:
                t=self.tails[w]
                p=t.project_inplace(b,inc)
                t.out=combine({j:2*c for j,c in p.items()},t.out,-1) if reflect else p
                return
            h=[self.eval_moment(w+(i,),b) for i in range(b)]
            avg=sum(h,Z)/b
            self.inc[w]=2*inc-self.inc[w] if reflect else inc
            for i in range(b):
                step(w+(i,),inc/b+F(b-1,b)*(h[i]-avg))
        step(a,Z)
        for w in self.internal:
            if not cone(a,b,w):
                self.inc[w]=-self.inc[w] if reflect else Z
        for w,t in self.tails.items():
            if not cone(a,b,w):
                t.out={j:-c for j,c in t.out.items()} if reflect else {}
    def dot(self,t):
        return sum((v*t.inc[w] for w,v in self.inc.items()),Z)+sum((v.dot(t.tails[w]) for w,v in self.tails.items()),Z)

def haar(a,w):
    if len(w)<=len(a) or not cone(a,2,w): return Z
    return F(1 if w[len(a)]==0 else -1,2**(len(w)-len(a)))

EX='a z a l b z r a l b z a b r z b a r z b l a z b'.split()
DOWN='a b z a z b l a r z b l a z a'.split()
CRT={'z':((),2),'a':((0,0),4),'b':((1,0),4),'l':((0,),2),'r':((1,),2)}
MIRROR=dict(zip('zablr','zbarl'))
def cuts(word,at=()):
    return [(at+CRT[g][0],CRT[g][1]) for g in word]
def front(w,k):
    return [(w+tuple((i>>j)&1 for j in reversed(range(k))),4) for i in range(2**k)]
def converter(w):
    f=lambda k:front(w,k)
    sh=[(w,2),(w+(0,),2),(w+(1,),2)]
    return (f(3)+f(2)+f(1)+sh+f(1)+f(4)+sh+f(4)+f(2)+f(3))[::-1]
W=(0,0)
Q=[(W,6),((),2),(W,6),((),2),(W,6)]
ROUTE=cuts([MIRROR[g] for g in DOWN],(0,))+cuts(EX)[::-1]
SHARED=cuts('abz')
L=Q+[1]+converter(W)
A=SHARED+ROUTE+[((),2),1]+converter(W)+L
assert len(A)==182
BACK=[-x if isinstance(x,int) else x for x in A[::-1]]

def flatten(seq,origin,seed):
    shift=sum(x for x in seq if isinstance(x,int))
    # Seed is an absolute spine-descendant word; a translation prepends zeros.
    at=(0,)*(shift-origin)+seed
    assert shift-origin>=0
    compiled=[]
    for op in seq:
        if isinstance(op,int): shift-=op
        else:
            assert shift-origin>=0
            compiled.append(((0,)*(shift-origin)+op[0],op[1]))
    return at,compiled

def prefix_set(roots):
    return {r[:k] for r in roots for k in range(len(r)+1)}

def prec(b,n,origin):
    w=(0,0,0)
    return flatten((converter(w) if b else [])+BACK*n,origin,w if b else w+(1,))

def bank(b,n,origin):
    w=(0,)*(3+2*n)
    return flatten(converter(w) if b else [],origin,w if b else w+(1,))

def build(internal,item):
    seed,ops=item
    f=Field(internal,seed)
    for a,b in ops:
        f.apply(a,b,True)
    return f

def run(N=2,bank_n=2):
    origin=-2*N
    slots=[(b,n) for n in range(1,N+1) for b in (False,True)]
    inp=[prec(*x,origin) for x in slots]
    bank_inp=[bank(b,n,origin) for n in range(bank_n) for b in (False,True)]
    orig=[((0,)*(-origin)+(b,),2) for b in (0,1)]
    four=[a for a,_ in orig]+[(0,)*(-origin)+(0,b) for b in (0,1)]
    internal=prefix_set([s for s,_ in inp+bank_inp]+[a for _,ops in inp+bank_inp for a,_ in ops]+[a for a,_ in orig]+four)
    print("trie",len(internal),flush=True)
    from copy import deepcopy
    f=[build(internal,x) for x in inp]
    print('prec components built',flush=True)
    same=lambda x,y:[[a.dot(b) for b in y] for a in x]
    orth=same(f,f)
    assert orth==[[F(i==j) for j in range(len(f))] for i in range(len(f))], orth
    both=[]
    first_e=[Field(internal,a) for a in four]
    print('visible first basis pair',same(first_e,f),flush=True)
    for a,b in orig:
        col=[]
        for x in f:
            y=deepcopy(x)
            y.apply(a,b,False)
            col.append(y)
        print('cut',a,same(col,col),flush=True)
        both.append(col)
    g=same(both[0],both[0]); gr=same(both[1],both[1])
    dg=[[F(i==j)-g[i][j]-gr[i][j] for j in range(len(f))] for i in range(len(f))]
    print('dark G', dg,flush=True)
    if N>=2:
        expected=[[F(5,9),Z,F(44449,295245),Z], [Z,F(5,9),-F(98993,590490),Z],
                  [F(44449,295245),-F(98993,590490),F(120517392283,154968195600),Z], [Z,Z,Z,F(1)]]
        assert [row[:4] for row in dg[:4]]==expected
    for i in range(len(dg)):
        for j in range(len(dg)):
            if i>=3 and i%2==1: assert dg[i][j]==F(i==j)
    h=[row[:] for row in dg]
    for i in range(len(h)):
        p=h[i][i]
        print('LDL pivot',i,p,flush=True)
        assert p>0
        for j in range(i+1,len(h)):
            for k in range(i+1,len(h)):
                h[j][k]-=h[j][i]*h[i][k]/p
    # Test whether cuts already make the bank silent and project the actual bank.
    bs=[build(internal,x) for x in bank_inp]
    assert all(v==0 for row in same(f,bs) for v in row)
    front=same(first_e,f)
    frontcut=[[sum((row[i]*row[j] for row in front),Z) for j in range(len(f))] for i in range(len(f))]
    assert frontcut==[[g[i][j]+gr[i][j] for j in range(len(f))] for i in range(len(f))]
    for (a,b),ys in zip(orig,both):
        vals=[]
        for x in bs:
            y=deepcopy(x)
            y.apply(a,b,False)
            vals.append(y.dot(y))
        print('bank cut energy',a,vals,flush=True)
        print('bank visible overlaps',same(ys,bs),flush=True)

if __name__=='__main__':
    import sys
    run(*map(int,sys.argv[1:]))
