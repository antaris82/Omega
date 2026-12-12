from fractions import Fraction as Q
from itertools import product, combinations
count=0
def check(p):
    global count
    assert p
    count+=1
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def j(a,s): return tuple(y for i,sgn in enumerate(s) for y in (-sgn*a[2*i+1],sgn*a[2*i]))
def flip(a,s): return tuple(y for i,sgn in enumerate(s) for y in (a[2*i],sgn*a[2*i+1]))
def dsq(a,b,s): return dot(b,b)-(dot(a,b)**2+dot(j(a,s),b)**2)/dot(a,a)
for n in range(2,7):
    ref=(1,)*n
    neg=(-1,)*n
    units=[tuple(Q(i==k) for i in range(2*n)) for k in range(2*n)]
    sample=units+ [tuple(Q(3,5)*a+Q(4,5)*b for a,b in zip(units[i],units[k])) for i,k in combinations(range(2*n),2)]
    for s in product((-1,1),repeat=n):
        found=False
        for i,k in combinations(range(n),2):
            a=tuple(u+v for u,v in zip(units[2*i],units[2*k]));b=j(a,ref)
            check(dot(a,a)==dot(b,b)==2)
            check(dsq(a,b,ref)==0)
            d=dsq(a,b,s)/2
            check(d==Q(1)-Q(s[i]+s[k],2)**2)
            check(d==(1 if s[i]!=s[k] else 0))
            found |= d==1
        check(found==(s!=ref and s!=neg))
        for a,b in zip(sample,sample[1:]+sample[:1]):
            check(dot(a,a)==dot(b,b)==1)
            check(flip(flip(a,s),s)==a)
            check(j(a,s)==flip(j(flip(a,s),ref),s))
            check(dot(a,b)==dot(flip(a,s),flip(b,s)))
            check(dsq(a,b,s)==dsq(flip(a,s),flip(b,s),ref))
            check(dsq(flip(a,s),flip(b,s),s)==dsq(a,b,ref))
            check(dsq(a,b,s)==dsq(b,a,s))
            check(0<=dsq(a,b,s)<=1)
            check(dsq(a,b,ref)==dsq(a,b,neg))
print('PASS exact rational reference checks:',count)
