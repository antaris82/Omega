from fractions import Fraction as Q
checks=0
def ck(b):
    global checks
    assert b
    checks+=1
# Orthogonal projection onto normal complement in a marked shell,
# independent coordinate construction: one incoming, k outgoing.
for k in range(1,65):
    normal=[Q(-1)]+[Q(1)]*k
    for c in range(1,k+1):
        u=[Q(i==c) for i in range(k+1)]
        dot=lambda a,b:sum(x*y for x,y in zip(a,b))
        a=[x-dot(u,normal)/dot(normal,normal)*y for x,y in zip(u,normal)]
        ck(a[0]==Q(1,k+1))
        ck(dot(a,normal)==0)
        ck(dot(a,a)==Q(k,k+1))
        ck(a[0]!=0)
# Abstract pair-block shift on finitely supported sequences, represented
# by pairs of rational coordinates. Isometric, J-compatible, not onto.
for n in range(1,65):
    x=[(Q(i-2,3),Q(2*i+1,5)) for i in range(n)]
    y=[(Q(1-i,7),Q(i+2,11)) for i in range(n)]
    shift=lambda v:[(Q(0),Q(0))]+v
    J=lambda v:[(-b,a) for a,b in v]
    E=lambda v,w:sum(a*c+b*d for (a,b),(c,d) in zip(v,w))
    ck(E(shift(x),shift(y))==E(x,y));ck(shift(J(x))==J(shift(x)))
    ck(shift(x)[0]==(0,0));ck(shift(x)[0]!=(1,0))
print(f'PASS {checks} exact finite-model checks; no infinite-carrier or kernel claim')
