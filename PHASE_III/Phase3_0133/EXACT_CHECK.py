"""Finite combinatorial and rational-complex counterchecks; not an Omega kernel test."""
from fractions import Fraction as F


def mul(a,b):
    return (a[0]*b[0]-a[1]*b[1],a[0]*b[1]+a[1]*b[0])


def sub(a,b):
    return (a[0]-b[0],a[1]-b[1])


def sq(a):
    return a[0]*a[0]+a[1]*a[1]


def conj(a):
    return (a[0],-a[1])


zero=(F(0),F(0));one=(F(1),F(0))
threshold=0
for z in range(-4,5):
    for j in range(-4,5):
        for b in range(7):
            for c in range(1,10):
                # Explicit reversed traversal from spine z: zero labels followed by c.
                path=[c]+[0]*max(0,j-z)
                base=z
                side=None
                valid=True
                for label in reversed(path):
                    if label>=b+2:
                        valid=False
                        break
                    if side is None:
                        if label==0: base+=1
                        else: side=label
                actual=valid and base==j and side==c
                assert actual==(j>=z and c<b+2)
                threshold+=1
print('PASS selected-side threshold finite model:',threshold)

captures=0
for z in range(-8,9):
    for n in range(1,41):
        initial=z-1
        assert initial<z and initial+n>=z
        assert initial-n<z
        captures+=1
print('PASS forward retention and backward noncapture finite model:',captures)

cycles=0
for m in range(1,81):
    bank=list(range(-m,m+1))
    shift={j:j+1 if j<m else -m for j in bank}
    inside=lambda j:j>=1
    ingress=sum(not inside(j) and inside(shift[j]) for j in bank)
    exit_count=sum(inside(j) and not inside(shift[j]) for j in bank)
    assert ingress==exit_count==1
    cycles+=1
print('PASS finite cycles have compensating exit:',cycles)

packets=0
phases=[one,(-F(1),F(0)),(F(0),F(1)),(F(0),-F(1)),(F(3,5),F(4,5)),(F(5,13),-F(12,13))]
for lam in phases:
    assert sq(lam)==1
    for N in range(1,51):
        for M in (-120,5):
            amp={M:one}
            for j in range(M+1,M+N):amp[j]=mul(amp[j-1],conj(lam))
            den=sum(sq(v) for v in amp.values())
            for step,phase in ((1,lam),(-1,conj(lam))):
                shifted={j+step:v for j,v in amp.items()}
                defect=sum(sq(sub(shifted.get(j,zero),mul(phase,amp.get(j,zero)))) for j in shifted.keys()|amp.keys())
                assert den==N and defect/den==F(2,N)
                packets+=1
print('PASS exact normalized packet endpoint error 2/N:',packets)
