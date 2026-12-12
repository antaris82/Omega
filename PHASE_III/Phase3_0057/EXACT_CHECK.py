from fractions import Fraction as F
from itertools import product
checks=0
def check(x):
    global checks
    assert x
    checks+=1
def t(q): return F(q-1,2*q*(q+1)**2)
def partial(p,n): return sum((t(q) for q in range(p,p+n)),F(0))
for p in range(2,31):
    check(t(p)>0)
    for n in range(0,51):
        check(partial(p,n+1)==t(p)+partial(p+1,n))
        N=p+n
        check(F(1,2*N)>F(1,2*(N+1)))
        check(F(1,1)/(N+F(1,2))-F(1,2*N)<=F(1,2*(N+1)))
        for m in (N+1,N+2,N+10):
            check(F(1,m*m)<=1/(m-F(1,2))-1/(m+F(1,2)))
for a,b in product(range(2,13),repeat=2):
    R=F(1,a)+F(1,a*b); S=F(1,b)+F(1,a*b)
    check(R-S==F(b-a,a*b))
    check((R==S)==(a==b))
    check(F(1,a)*F(1,b)==F(1,b)*F(1,a))
def dist(u,v):
    k=0
    for a,b in zip(u,v):
        if a!=b:break
        k+=1
    return len(u)+len(v)-2*k
check(dist('aa','ab')==2);check(dist('aa','ba')==4)
check(F(1,dist('aa','ab'))!=F(1,dist('aa','ba')))
def reduced(a,b,c,d):
    return a*a+b*b+c*c+d*d-F((a+b)**2+(c+d)**2,3)
def direct(a,b,c,d,u,v):
    return u*u+v*v+(a-u)**2+(b-u)**2+(c-v)**2+(d-v)**2
for a,b,c,d in product(range(-2,3),repeat=4):
    u,v=F(a+b,3),F(c+d,3)
    check(direct(a,b,c,d,u,v)==reduced(a,b,c,d))
    for i,j in ((F(1,3),0),(0,F(-2,3)),(F(1,2),F(-1,4))):
        check(direct(a,b,c,d,u+i,v+j)-reduced(a,b,c,d)==3*(i*i+j*j))
check(reduced(1,-1,0,0)==2);check(reduced(1,0,-1,0)==F(4,3))
print(f'PASS {checks} exact rational checks; external finite models and scalar identities only; not Lean/Omega validation')
