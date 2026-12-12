from fractions import Fraction as F

checks=0
def check(x):
    global checks
    assert x
    checks+=1

def mul(A,B):
    return tuple(tuple(sum(A[i][k]*B[k][j] for k in range(2)) for j in range(2)) for i in range(2))
def mv(A,v):
    return tuple(sum(A[i][j]*v[j] for j in range(2)) for i in range(2))
def reflect(A):
    return tuple(tuple(2*A[i][j]-int(i==j) for j in range(2)) for i in range(2))
def energy(v,e):
    return v[0]**2+e*v[1]**2
def crossing(T,e,q,lam,adjacent):
    u=(F(1),F(0)); prev=u; half=None; high=None; sign_cross=None
    for n in range(1,10*q+1):
        v=mv(T,u)
        check(energy(v,e)==1)
        if half is None and e*v[1]**2>=F(1,2): half=n
        if high is None and e*v[1]**2>=1-lam: high=n
        if n<=q//4 and adjacent: check(e*v[1]**2<=F(1,4))
        if sign_cross is None and (-1)**n*v[0]<=0:
            sign_cross=n
            check(max(e*u[1]**2,e*v[1]**2)>=1-lam)
        u=v
        if half is not None and (not adjacent or high is not None):break
    check(half is not None and half<=8*q)
    if adjacent:
        check(half>F(q,4))
        check(high is not None and high<=10*q)
    return half,high

def threshold(s):
    # least n with s^n <= 1/2, by exact integer comparisons
    p,d=s.numerator,s.denominator
    assert 0<=p<d
    def passed(n): return 2*pow(p,n)<=pow(d,n)
    lo,hi=0,1
    while not passed(hi): hi*=2
    while hi-lo>1:
        m=(lo+hi)//2
        if passed(m):hi=m
        else:lo=m
    check(passed(hi) and not passed(hi-1))
    return hi

P=((F(1),F(0)),(F(0),F(0)))
I=((F(1),F(0)),(F(0),F(1)))
table=[]
for q in range(2,65):
    gap=F(q-1,q**3)
    for f in sorted({q+1,q+2,2*q,5*q}):
        for k in (1,2,4):
            lam=F(f-q,(q+1)*(f-1))*(1-F(1,q**(2*k)))
            adjacent=f==q+1 and k==1
            check(gap<=lam<F(1,q+1))
            if adjacent:check(lam==gap)
            e=lam*(1-lam)
            a=2*lam-1
            Q=((lam,e),(F(1),1-lam))
            check(mul(Q,Q)==Q)
            check(Q[0][1]==e*Q[1][0]) # Gram-selfadjoint
            T=mul(reflect(P),reflect(Q))
            check(T==((a,2*e),(F(-2),a)))
            check(a*a+4*e==1)
            u=(F(1),F(0));dprev,dcur=F(0),F(1)
            for n in range(11):
                check(energy(u,e)==1)
                check(e*u[1]**2==4*e*dprev*dprev)
                check(u[1]==-2*dprev)
                check(e*u[1]**2<=4*n*n*e)
                u=mv(T,u)
                dprev,dcur=dcur,2*a*dcur-dprev
            h,higher=crossing(T,e,q,lam,adjacent)
            survival=threshold(a*a)
            check(survival<=q*q)
            if adjacent:
                check(survival>=F(q*q,8))
                if q in (2,4,8,16,32,64):
                    table.append((q,h,survival,higher))
                # all finite first-loss weights plus survival sum to one
                rem=F(1);lost=F(0)
                for n in range(12):
                    w=(1-a*a)*rem
                    check(w>=0)
                    lost+=w;rem*=a*a
                    check(lost+rem==1)
                # perturbations on the plane, rational unit parametrization
                for t in (F(-1,8),F(1,8),F(1,16)):
                    v=((1-e*t*t)/(1+e*t*t),2*t/(1+e*t*t))
                    check(energy(v,e)==1)
                    check(energy((v[0]-1,v[1]),e)<=F(1,64))
                    v0=v;u=(F(1),F(0))
                    for n in range(higher+1):
                        check(energy((v[0]-u[0],v[1]-u[1]),e)==energy((v0[0]-1,v0[1]),e))
                        if n<=q//4:check(e*v[1]**2<F(1,2))
                        if n==higher:check(e*v[1]**2>=F(9,16))
                        u=mv(T,u);v=mv(T,v)
# Finite model of same-arity laminar block projectors (not actual Omega execution)
for n in range(1,8):
    masks=[(1<<n)-1]+[1<<i for i in range(n)]
    for p in masks:
        for a in masks:
            for d in masks:
                check((p&a)&d==(p&d)&a)
                # product of the two reflections acts by signs, preserving every coordinate square
                v=tuple(F(i+1,n+1) for i in range(n))
                w=tuple((-1 if ((a>>i)&1)!=((d>>i)&1) else 1)*v[i] for i in range(n))
                check(sum(w[i]**2 for i in range(n) if (p>>i)&1)==sum(v[i]**2 for i in range(n) if (p>>i)&1))
print('PASS',checks,'exact rational/integer assertions')
print('q, first half exit, monitored half survival, first >= 1-lambda exit')
for r in table:print(*r)
