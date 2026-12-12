from fractions import Fraction as Q
from itertools import product, permutations
from collections import Counter

counts=Counter()
# Prefix partial maps on words: U V^{-1} replaces prefix V by U.
def mul(x,y):
    if x is None or y is None:return None
    u,v=x;s,t=y
    if s[:len(v)]==v:return (u+s[len(v):],t)
    if v[:len(s)]==s:return (u,t+v[len(s):])
    return None

def evalraw(t):
    tag=t[0]
    if tag=='z':return None
    if tag=='o':return ((),())
    if tag=='f':return ((t[1],),())
    if tag=='b':return ((),(t[1],))
    return mul(evalraw(t[1]),evalraw(t[2]))

def profile(t):
    tag=t[0]
    if tag=='f':return (1,0)
    if tag=='b':return (0,1)
    if tag!='m':return (0,0)
    a,b=profile(t[1]);c,d=profile(t[2]);return (a+c,b+d)

def nf(u,v):
    f=('o',);b=('o',)
    for c in reversed(u):f=('m',('f',c),f)
    for c in reversed(v):b=('m',b,('b',c))
    return ('m',f,b)

for b in range(1,4):
    words=[w for n in range(4) for w in product(range(b),repeat=n)]
    for u,v in product(words,repeat=2):
        t=nf(u,v)
        for k in range(7):
            assert evalraw(t)==(u,v) and profile(t)==(len(u)+k,len(v)+k)
            counts['nonzero_profiles']+=1
            t=('m',t,('m',('b',0),('f',0)))
    for p,q in product(range(10),repeat=2):
        t=('m',('z',),nf((0,)*p,(0,)*q))
        assert evalraw(t) is None and profile(t)==(p,q)
        counts['zero_profiles']+=1

# Eventually constant rays, exact completed sum of the binary series.
def encode(r,c):
    prefix,tail=r
    return sum((Q(1,2**(i+1)) for i,x in enumerate(prefix) if x==c),Q(0)) + (Q(1,2**len(prefix)) if tail==c else 0)
for b in range(2,7):
    rr=[((a,),z) for a,z in product(range(b),repeat=2)]
    for a,z in permutations(range(b),2):
        assert all(encode(((a,),z),c)==encode(((z,),a),c) for c in range(b))
        counts['simultaneous_collisions']+=b
    for p in permutations(range(b)):
        for c in range(b):
            assert all(encode((tuple(p[a] for a in r[0]),p[r[1]]),c)==encode(r,c) for r in rr)==(p[c]==c)
            counts['rename_iff']+=1

# Constructive square bound and exact singleton-support energy, rational comparison model.
for k in range(12):
    r=Q(1,2**k)
    for j in range(-20,21):
        d=r*Q(j,20)
        assert (r-d)*(r+d)==r*r-d*d>=0 and d*d<=r*r<=r
        for edges in [(),(0,),(1,),(2,),(0,1),(0,2),(1,2),(0,1,2)]:
            e=sum((d*d if edge==0 else Q(0) for edge in edges),Q(0))
            assert e<=r and (0 not in edges or e==d*d)
            counts['energy_probes']+=1
print(dict(counts))
