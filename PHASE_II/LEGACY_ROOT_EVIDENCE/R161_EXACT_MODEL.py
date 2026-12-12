from fractions import Fraction as F
from random import Random
from itertools import product
rng = Random(161)
checks = 0
def check(h):
    global checks
    assert h
    checks += 1
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def tr(A): return list(map(list,zip(*A)))
def mul(A,B): return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B): return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(a,A): return [[a*x for x in row] for row in A]
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def vec(A,x): return [dot(a,x) for a in A]
def proj(x): return [[a*b/dot(x,x) for b in x] for a in x]
for n in range(2,9):
    I=eye(n)
    for _ in range(50):
        x=[F(rng.randrange(-4,5)) for _ in range(n)]; y=[F(rng.randrange(-4,5)) for _ in range(n)]
        if not any(x) or not any(y): continue
        P,Q=proj(x),proj(y)
        S=add(scale(2,P),scale(-1,I)); K=add(mul(P,Q),scale(-1,mul(Q,P))); M=mul(K,S)
        check(mul(S,S)==I)
        check(tr(S)==S)
        check(mul(K,S)==scale(-1,mul(S,K)))
        check(tr(K)==scale(-1,K))
        check(tr(M)==M)
        check(mul(tr(K),S)==mul(S,K))
        check(mul(tr(M),S)==scale(-1,mul(S,M)))
        check(mul(M,M)==scale(-1,mul(K,K)))
        check(dot(x,vec(S,x))==dot(x,x))
        z=vec(add(I,scale(-1,P)),y)
        check(dot(z,vec(S,z))==-dot(z,z))
        check(dot(y,vec(mul(M,M),y))==dot(vec(K,y),vec(K,y)))
# Direct edge-current model of a star with one parent + b children.
for b in range(1,13):
    cols=[]
    for i in range(b):
        # Unit injection at child i, withdrawal at the parent; edge orientations fixed out of centre.
        cols.append([F(-1)]+[F(i==j) for j in range(b)])
    G=[[dot(x,y) for y in cols] for x in cols]
    check(G==[[F(1+(i==j)) for j in range(b)] for i in range(b)])
    # Independent Schur elimination of the centre of the unit star, then ground parent.
    D=[[F(i==j)-F(1,b+1) for j in range(b)] for i in range(b)]
    check(mul(D,G)==eye(b)); check(mul(G,D)==eye(b))
    for _ in range(25):
        a=[F(rng.randrange(-5,6)) for _ in range(b)]; z=[F(rng.randrange(-5,6)) for _ in range(b)]
        av=[-sum(a)]+a; zv=[-sum(z)]+z
        check(dot(av,zv)==dot(a,vec(G,z)))
        av1=av[-1:]+av[:-1]; zv1=zv[-1:]+zv[:-1]
        check(sum(av1)==0 and sum(zv1)==0)
        check(dot(av1,zv1)==dot(av,zv))
# Five-cycle and its conjugation action on the finite charge carrier (not a global tree map).
for basis in eye(5):
    v=basis
    for _ in range(5): v=v[-1:]+v[:-1]
    check(v==basis)
print(f'PASS R161 exact rational finite-model assertions: {checks}')
print('Finite matrix/current checks only; no Lean elaboration or proof of a global spin structure.')
