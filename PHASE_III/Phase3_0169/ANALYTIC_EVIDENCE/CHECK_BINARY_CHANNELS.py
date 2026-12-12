from fractions import Fraction as Q
from itertools import product

# Finite combinatorial checks only: rooted word prefix and edge permutations.
# Full-tail vectors restricted to a finite set of edge endpoints retain their
# sign covariance. This is not a finite surrogate for the infinite operator.
labels=range(4)
words=[w for n in range(5) for w in product(labels,repeat=n)]
wordset=set(words)
def swap(w,u):
    n=len(u)
    if len(w)>n and w[:n]==u and w[n]<2:
        return w[:n]+(1-w[n],)+w[n+1:]
    return w
def haar(w,e):
    if len(e)<=len(w) or e[:len(w)]!=w: return Q(0)
    a=e[len(w):]
    if max(a)>1:return Q(0)
    return Q(1 if a[0]==0 else -1,2**len(a))
anchors=[w for w in words if len(w)<4]
cases=0
for u in anchors:
    assert {swap(w,u) for w in words}==wordset
    for w in words:
        assert swap(swap(w,u),u)==w
        if w: assert swap(w,u)[:-1]==swap(w[:-1],u)
    for w in anchors:
        for p in (2,3,4):
            assert {swap(w+(i,),u) for i in range(p)}=={swap(w,u)+(i,) for i in range(p)}
            cases+=1
print('PASS: finite flag-preserving subtree swap and parent incidence:',cases)
binary=[w for w in anchors if all(i<2 for i in w)]
cases=0
for v in binary:
    for w in binary:
        if v==w: continue
        # choose deeper anchor (either if incomparable at equal depth)
        u,other=(v,w) if len(v)>=len(w) else (w,v)
        for e in words[1:]:
            assert haar(u,swap(e,u))==-haar(u,e)
            assert haar(other,swap(e,u))==haar(other,e)
            cases+=1
for w in binary:
    v=(0,)*len(w)
    for i in range(len(w)):
        if v[i]!=w[i]: v=swap(v,v[:i])
    assert v==w
print('PASS: finite Haar sign-separation and binary path transitivity:',cases)
# Actual analytic centered radial Gram formula for weighted readouts.
def fgram(p,c,r,d):
    if c>=p or d>=r: return Q(0)
    a,b=Q(p-1,p),Q(r-1,r)
    arm=1+Q(1,max(p,r)-1)
    return a*b*arm*sum((Q(i==c)-Q(1,p))*(Q(i==d)-Q(1,r)) for i in range(min(p,r)))
cases=0
for p in range(2,34):
    for r in range(2,p+1):
        for c in range(p+1):
            assert fgram(p,c,r,c)==fgram(r,c,r,c)
            cases+=1
print('PASS: exact weighted same-edge Gram/telescoping identities:',cases)
assert (Q(9,4)+Q(17,7))**2<=22
assert 1+Q(7,18)+Q(6,7)<=Q(9,4)
assert Q(1,2)<=Q(5,7)**2 and Q(1,2)<=Q(17,24)**2
assert Q(1,3)<=Q(7,12)**2 and Q(1,6)<=Q(5,12)**2
assert 2*(2*6+22+1)==70
assert 1- Q(1,2)**2==Q(3,4)<(1-2*Q(1,16))**2
print('PASS: scalar synthesis majorants and exact calibration obstruction')
for s in (Q(4),Q(1),Q(1,4),Q(1,8),Q(1,16),Q(1,64),Q(1,256)):
    lo=Q(216662,10**6)**2/(Q(871186,10**6)+3*s/4)
    hi=Q(1292318,10**6)-Q(7,16)
    assert 0<lo<hi
    n=lo*10**6; k=n.numerator//n.denominator
    print('s=',s,' lower=',f'{k//10**6}.{k%10**6:06d}',' upper=',float(hi))
# Exact comparison matrix: identical 2x2 blocks, no claim of actual Omega L.
a,b,d=Q(5,4),Q(-1,4),Q(1,2)
for s in (Q(1),Q(1,8),Q(1,100)):
    g=(d+s)/((a+s)*(d+s)-b*b)
    assert a+s-1/g==b*b/(d+s)
    assert (b/(d+s))**2==b*b/(d+s)**2
print('PASS: scalar Schur and slope identities in comparison blocks')
