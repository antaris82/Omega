from fractions import Fraction as F
from itertools import product
c,d=F(4,5),F(3,5)
checks=0
def check(p):
    global checks
    assert p
    checks+=1
# Exact response recurrence on the derived incoming/core/outgoing model.
for a,b in product([F(-3,4),F(-1,5),F(0),F(2,7),F(1)],repeat=2):
    aa=c*a-d*b; e=d*a+c*b
    check(aa*aa+e*e==a*a+b*b)
    check(c*aa+d*e==a)
    check(-d*aa+c*e==b)
for n in range(1,81):
    held=c**n
    out=[d*c**(n-j) for j in range(1,n+1)]
    check(held*held+sum(v*v for v in out)==1)
    check(sum(v*v for v in out)==1-c**(2*n))
    check(c**(2*(n-1))-held*held==d*d*c**(2*(n-1)))
# All-pass impulse energy and tail; generating function denominator cancellation.
a=F(0); es=[]
for n in range(80):
    b=F(int(n==0)); a,e=c*a-d*b,d*a+c*b;es.append(e)
    check(e==(c if n==0 else -d*d*c**(n-1)))
    check(sum(v*v for v in es)+a*a==1)
for z in [F(-2,3),F(-1,4),F(0),F(1,4),F(1)]:
    check(c-d*d*z/(1-c*z)==(c-z)/(1-c*z))
# Fixed-shell map: general density on a two-dimensional regional test plus flag.
for u,v,p in product([F(0),F(1,5),F(1,4)],repeat=3):
    if u+v+p>1:continue
    for n in range(1,21):
        x,y,q=u,v,p
        for _ in range(n):
            x,y,q=c*c*x,F(0),q+(1-c*c)*x+y
        check(x==c**(2*n)*u and y==0 and q==p+u+v-x)
        check(x+y+q==u+v+p)
# Independent weighted-coordinate routing check of Dot's two-line reflections.
w=[F(k,24) for k in (6,2,1,1,14)]
y=[F(1)]*5
a=[F(v) for v in (1,-1,1,-1,1)]
b=[F(v) for v in (-1,-1,-1,1,1)]
def pair(x,y):return sum(u*v*t for u,v,t in zip(x,y,w))
def reflect(u,x):return [2*pair(u,x)*p-q for p,q in zip(u,x)]
check(pair(a,a)==pair(b,b)==pair(y,y)==1)
check(pair(y,a)==F(3,4));check(pair(y,b)==F(1,4));check(pair(a,b)==F(1,3))
t=reflect(b,reflect(a,y))
check(t==[-1,2,-1,3,0]);check(pair(y,t)==0);check(pair(t,t)==1)
for v in product([F(-1),F(0),F(1)],repeat=5):
    q=reflect(b,reflect(a,v))
    check(pair(q,q)==pair(v,v));check(reflect(a,reflect(b,q))==list(v))
check((2*d*c)**2==F(576,625))
check((c+d)**2/2==F(49,50));check((c-d)**2/2==F(1,50))
print('PASS',checks,'exact rational model assertions; no kernel or global carrier test')
