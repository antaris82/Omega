from fractions import Fraction as Q
from itertools import product
import random
ncheck=0
def check(p):
    global ncheck
    assert p
    ncheck+=1

def matchings(indices):
    if not indices:
        yield ()
        return
    i,*rest=indices
    for j in rest:
        for pairs in matchings([k for k in rest if k!=j]):
            yield ((i,j),)+pairs
for n in range(11):
    ms=[p for p in matchings(list(range(n))) if all(j==i+1 for i,j in p)]
    check(len(ms)==int(n%2==0))
    if ms: check(ms[0]==tuple((i,i+1) for i in range(0,n,2)))

def rot(x,pairs):
    y=[Q(0)]*len(x)
    for i,j in pairs: y[i],y[j]=-x[j],x[i]
    return tuple(y)
def dot(x,y):return sum(a*b for a,b in zip(x,y))
for x in product(range(-2,3),repeat=4):
    j=rot(x,((0,1),(2,3))); k=rot(x,((0,2),(1,3)))
    check(rot(j,((0,1),(2,3)))==tuple(-a for a in x));check(dot(j,j)==dot(x,x));check(dot(x,j)==0)
    check(rot(k,((0,2),(1,3)))==tuple(-a for a in x));check(dot(k,k)==dot(x,x))
check(rot((1,0,0,0),((0,1),(2,3)))!=(rot((1,0,0,0),((0,2),(1,3)))))
# P projects to first coordinate; Q to (c,s), with rational unit-circle parameterization.
for k in range(1,30):
    t=Q(k,31);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t);l=c*c;r=1/(c*s)
    for x,y in product(range(-3,4),repeat=2):
        # [P,Q] = [[0,cs],[-cs,0]], W=Q U-l U=(0,cs).
        check((r*c*s*y,-r*c*s*x)==(y,-x));check((-r*c*s*y,r*c*s*x)==(-y,x))
    check(r>0 and l>0 and l<1)

def cross(x,y):return (x[1]*y[2]-x[2]*y[1],x[2]*y[0]-x[0]*y[2],x[0]*y[1]-x[1]*y[0])
def mul(q,r,s):
    a,*x=q;b,*y=r;z=cross(x,y)
    return (a*b-dot(x,y),*(a*v+b*u+s*w for u,v,w in zip(x,y,z)))
def F(q):a,b,c,d=q;return a,b,c,-d
rng=random.Random(3013)
for _ in range(1000):
    q=tuple(Q(rng.randrange(-20,21),rng.randrange(1,10)) for i in range(4));r=tuple(Q(rng.randrange(-20,21),rng.randrange(1,10)) for i in range(4))
    a,b,c,d=F(q)
    check(F(mul((0,1,0,0),q,-1))==(-b,a,-d,c));check(F(mul((0,0,1,0),q,-1))==(-c,d,a,-b));check(F(mul(q,r,-1))==mul(F(q),F(r),1));check(dot(F(q),F(q))==dot(q,q))
print('PASS',ncheck,'exact finite-model assertions; not Lean or Omega execution')
