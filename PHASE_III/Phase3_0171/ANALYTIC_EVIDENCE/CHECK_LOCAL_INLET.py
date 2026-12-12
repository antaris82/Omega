from fractions import Fraction as Q
from itertools import product
import random

# Exact coordinate realization of the already derived orthogonal layer/label relations.
# Not a separate numerical Omega implementation and not a Lean kernel test.
selected=(1,2)
def W(v):
    out={}
    for (j,a),c in v.items():
        k=(1-j if j in (0,1) and a in selected else j)+2
        assert (k,a) not in out
        out[k,a]=c
    return out

def energy(v, pred):
    return sum((c*c for (j,a),c in v.items() if pred(j,a)),Q(0))

def parity(v,a):
    return energy(v,lambda j,b:j>=3 and j%2==1 and b==a)

def read_layer(v,k):
    return energy(v,lambda j,a:j==k)

checks=0
for n,a in product(selected,(0,3,4,5)):
    x={(0,n):Q(1)}; y={(1,a):Q(1)}
    assert read_layer(x,3)==read_layer(y,3)==0
    for k in range(1,21):
        x,y=W(x),W(y)
        assert read_layer(x,2*k+1)==read_layer(y,2*k+1)==1
        assert set(x).isdisjoint(y) and parity(x,n)==1 and parity(y,n)==0
        checks+=1
print('PASS local coarse mimic and exact label rejection:',checks)
rng=random.Random(171); checks=0
for _ in range(80):
    v={(j,a):Q(rng.randint(-9,9),rng.randint(1,7)) for j in range(-10,14) for a in range(5)}
    w=v
    for t in range(1,9):
        w=W(w)
        for a in selected:
            predicted=parity(v,a)+sum((v.get((-2*k,a),Q(0))**2 for k in range(t)),Q(0))
            assert parity(w,a)==predicted
            assert w.get((2*t+1,a),Q(0))==v.get((0,a),Q(0))
            checks+=1
print('PASS exact all-input parity pullback and transported line read:',checks)
# Retention: exact cyclic model with rank r, one dark slot, saturates long-run mean.
for r in range(1,101):
    j=0; weights=[]
    for k in range(4*(r+1)):
        j=(j+1)%(r+1);weights.append(int(j!=0))
    assert Q(sum(weights),len(weights))==Q(r,r+1)
print('PASS sharp rank ceiling comparison cycles: 100')
# Algebraic finite-rank bound and near-perfect retention threshold, scalar arithmetic only.
for r in range(1,16):
    for n in range(1,31):
        for eps in (Q(0),Q(1,100),Q(1,10),Q(1,2)):
            lhs=(1-eps)**2-r*eps
            if lhs>0 and n*(1-eps)**2<=r*(1+(n-1)*eps):
                assert n<=r*(1-eps)/lhs
print('PASS quantitative retention rearrangement: 1800 parameter cases')
