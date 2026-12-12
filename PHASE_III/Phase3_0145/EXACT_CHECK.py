from fractions import Fraction as F

checks = 0

def check(value):
    global checks
    assert value
    checks += 1

c, d = F(4, 5), F(3, 5)
r = c*c
check(c*c+d*d == 1)
check(sum([8,4,2,3,2,16,3,16,4,8]) == 66)

def dot(x,y):
    return sum(a*b for a,b in zip(x,y))

g1 = (d,c,F(0))
g2 = (d*c,-d*d,c)
check(dot(g1,g2)==0)
check(dot(g1,g1)==dot(g2,g2)==1)
w = tuple(a+c*b for a,b in zip(g1,g2))
check(dot(w,w)==1+c*c)
check(w[0]**2/dot(w,w)==F(369,625))
check((w[1]**2+w[2]**2)/dot(w,w)==F(256,625))
check(F(369,625)-F(256,625)==F(113,625))
for n in range(1,81):
    p=1-r**n
    check(p/r**n==r**(-n)-1)
    check(p+p*p/(1-p)==p/r**n)
check(r**(-1)-1==F(9,16))
check(r**(-2)-1==F(369,256))
for rr in [F(1,2),F(16,25),F(2,3),F(4,5),F(9,10)]:
    u=F(0); signed=F(0)
    for n in range(100):
        sign=1 if u>=0 else -1
        signed+=(1-rr)*rr**n*sign
        u=(u-(1-rr)*sign)/rr
        check(abs(u)<=1)
        check(signed==-rr**(n+1)*u)
u=F(0); total=F(0)
for n in range(100):
    sign=1 if u>=0 else -1
    a=c**n*u
    b=d*c**(n-1)*(sign-u)
    e=sign*d*c**n
    un=(u-(1-r)*sign)/r
    an=c**(n+1)*un
    check(an==c*a-d*b)
    check(e==d*a+c*b)
    check(a*a+b*b==an*an+e*e)
    check(e*e==(1-r)*r**n)
    total+=b*b
    check(total==1-r**(n+1)+an*an)
    check(1-r**(n+1)<=total<=1)
    check(abs(un)<=1)
    u=un
for k in range(1,81):
    check(r**(2*k)<F(1,2)**k)
print(f'PASS {checks} exact rational checks; finite checks of algebra and bounds, not a Lean proof')
