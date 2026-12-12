from fractions import Fraction as F
count=0
def check(b):
    global count
    assert b
    count+=1

def h(j): return F(0) if j<0 else -F(1) if j==0 else F(1,2**j)
for d in range(65):
    for N in range(1,65):
        r=sum(h(j)*h(j+d) for j in range(N+1))+F(1,3*2**(2*N+d))
        check(r==(F(4,3) if d==0 else -F(2,3*2**d)))
        check(-int(d==0)+r/4==(-F(2,3) if d==0 else -F(1,6*2**d)))
for p in range(2,30):
    for f in range(p+1,60):
        for k in range(1,10):
            l=F(f-p,(p+1)*(f-1))*(1-F(1,p**(2*k)))
            check(0<l<F(1,p+1)<=F(1,3))
            if p==2: check(4*l*(1-l)<F(8,9))
check(2*F(4-2,(2+1)*(4-1))*(1-F(1,4))==F(1,3))
for f in range(3,60):
    C=F(f-2,4*(f-1))
    for i in range(-100,101):
        c=F(i,100); l=C*8*(1-c)/(5-4*c)
        check(0<=l<=16*C/9<1)
        if f==3: check(l==(1-c)/(5-4*c))
for i in range(-100,101):
    c=F(i,20)
    check(max(abs(1-c),abs(c))>=F(1,2))
    for j in range(-10,11):
        x=F(j,5)
        check(max(abs(x-c),abs(-x-c))>=abs(x))
print('PASS',count,'exact rational comparisons; finite checks, not kernel or spectral proofs.')
