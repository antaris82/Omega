from fractions import Fraction as Q
from math import comb
from random import Random
from itertools import product

rng = Random(195)

def val():
    return Q(rng.randrange(-17, 18), rng.randrange(1, 13))

def energy(rows, a, b):
    return sum((u*a+v*b)**2 for u,v in rows)

checks = 0
r,t = Q(9,25),Q(16,25)
a,b = Q(4,5),Q(3,5)
for i in range(1600):
    # Different output dimensions, arbitrary linear maps (not necessarily contractions).
    l = [(val(),val()) for _ in range(1+i%5)]
    m = [(val(),val()) for _ in range(1+(i+2)%7)]
    traces = []
    for rows in (l,m):
        k = sum(u*u for u,v in rows)
        z = sum(2*u*v for u,v in rows)
        p = sum(v*v for u,v in rows)
        tr = 2*(k+p)
        traces.append(tr)
        for A,B in ((a,b),(b,a)):
            h = energy(rows,A,B)
            j = energy(rows,A,-B)
            assert h == k*A*A+z*A*B+p*B*B
            assert h+j == 2*k*A*A+2*p*B*B
            assert r*tr <= h+j <= t*tr
            checks += 3
    errs = []
    for A,B,prefer_l in ((a,b,True),(a,-b,True),(b,a,False),(b,-a,False)):
        EL,ER = energy(l,A,B),energy(m,A,B)
        if EL+ER:
            errs.append((ER if prefer_l else EL)/(EL+ER))
    if len(errs)==4:
        assert max(errs) >= r/(r+t)
        checks += 1
    x,y,u,v,s,h,k = (val() for _ in range(7))
    assert (x*s)**2+(x*h)**2-(y*u)**2-(y*v)**2 == x*x*(s*s+h*h)-y*y*(u*u+v*v)
    assert (k*x*s,k*x*h,k*y*u,k*y*v) == tuple(k*z for z in (x*s,x*h,y*u,y*v))
    X,Y = val(),val()
    assert ((x+X)*s,(x+X)*h,(y+Y)*u,(y+Y)*v) == tuple(A+B for A,B in zip((x*s,x*h,y*u,y*v),(X*s,X*h,Y*u,Y*v)))
    checks += 3
print(f'PASS: {checks} exact quadratic-read, margin and product identities')

def masses(n,w):
    return [comb(n,k)*w**k*(1-w)**(n-k) for k in range(n+1)]

def split(n,w,q):
    a,b=masses(n,w),masses(n,q)
    L=R=T=Q(0)
    for k,j in product(range(n+1),repeat=2):
        p=a[k]*b[j]
        if k>j: L+=p
        elif k<j: R+=p
        else: T+=p
    return L,R,T

# Independent exact polynomial integral, not a sampled uniform q.
def integrated_binomial(n,j):
    return comb(n,j)*sum(Q((-1)**i*comb(n-j,i),j+i+1) for i in range(n-j+1))

c = 0
for n in (1,2,3,4,8,12,16,24,32):
    integral = [integrated_binomial(n,j) for j in range(n+1)]
    assert all(x == Q(1,n+1) for x in integral)
    c += n+1
    for w in [Q(i,10) for i in range(11)]:
        a = masses(n,w)
        assert sum(a)==1
        mean = sum(k*p for k,p in enumerate(a))
        var = sum((k-mean)**2*p for k,p in enumerate(a))
        assert mean == n*w and var==n*w*(1-w)
        L = sum(a[k]*sum(integral[:k]) for k in range(n+1))
        R = sum(a[k]*sum(integral[k+1:]) for k in range(n+1))
        T = sum(a[k]*integral[k] for k in range(n+1))
        assert (L,R,T)==(Q(n,n+1)*w,Q(n,n+1)*(1-w),Q(1,n+1))
        c += 4
        for q in [Q(i,10) for i in range(11)]:
            L,R,T=split(n,w,q)
            assert L+R+T==1 and min(L,R,T)>=0
            assert split(n,q,w)==(R,L,T)
            if w!=q:
                err=1-(L if w>q else R)
                bound=(w*(1-w)+q*(1-q))/(n*(w-q)**2)
                assert err<=bound
                c+=1
            else:
                assert L==R
                c+=1
            c+=2
print(f'PASS: {c} exact count-partition, mean, variance, integrated mass and tail-bound checks')
for n in (4,16,64,256):
    w,q=Q(16,25),Q(9,25)
    L,R,T=split(n,w,q)
    print(f'N={n}: L={float(L):.12f}, R={float(R):.12f}, tie={float(T):.12f}, total exactly one')
