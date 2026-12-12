from fractions import Fraction as F
from itertools import product
import random
count=0
def check(b):
    global count
    assert b
    count+=1

def g(j): return F(1,3*2**abs(j))
def h(j): return F(0) if j<0 else -F(1) if j==0 else F(1,2**j)
for j in range(-400,401):
    check(5*g(j)-2*g(j-1)-2*g(j+1)==int(j==0))
    check(g(j)==g(-j))
for d in range(65):
    for N in range(1,50):
        corr=sum(h(j)*h(j+d) for j in range(N+1))+F(1,3*2**(2*N+d))
        check(corr==(F(4,3) if d==0 else -F(2,3*2**d)))
        # -U compressed: 1 - 2*EFE = (1+G)/2 at f=3
        check(int(d==0)-corr/4==(int(d==0)+g(d))/2)
for f in range(3,81):
    a=F(2*(f-2),f-1)
    for i in range(-100,101):
        x=F(i,100); d=1-x
        lam=a*d/(1+4*d)
        check(0<=lam<=2*a/9<1)
        speed2=a*(1+x)/((5-4*x)**2*(5-a+(a-4)*x))
        check(0<=speed2<=2*a)
        check(2*(1-2*lam)==2-a+a/(1+4*d))
        check((1+4*d)*(-4*lam)==-4*a*d)
for B,N in product(range(20),range(20,50)):
    for M in (1,5,20):
        s=sum(F(1,4**(N+j-B+1)) for j in range(1,M+1))
        remainder=F(1,3*4**(N+M-B+1))
        check(s+remainder==F(1,12*4**(N-B)))
for j in range(1,30):
    # Use a rational upper bound on the squared norm via (u+v)^2 <= 2u^2+2v^2.
    check(2*F(1,2**(j+2))+2*F(1,12*4**(j+2))<=F(1,2**j))
# Distinct binary masks of the side bank give distinct exact compression expectations.
C=F(1,8)
for n in range(1,11):
    vals={sum(C*F(b,4**i) for i,b in enumerate(bits)) for bits in product((0,1),repeat=n)}
    check(len(vals)==2**n)
    for a,b in zip(sorted(vals),sorted(vals)[1:]):
        check(b-a>=C/4**(n-1))
# Phase error algebraic pieces only (the trigonometric bounds in the report are analytical).
for i in range(1,101):
    t=F(i,200); dl=t*t/2-t**4/24; du=t*t/2
    for d in (dl,du):
        lam=d/(1+4*d)
        check(0<=t*t/2-lam<=F(25,24)*t**4)
# Test generic centered recurrence identity by exact rational two-projector matrices.
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def add(A,B):return [[x+y for x,y in zip(a,b)] for a,b in zip(A,B)]
def scale(a,A):return [[a*x for x in row] for row in A]
I=[[F(1),F(0)],[F(0),F(1)]];P=[[F(1),F(0)],[F(0),F(0)]]
for i in range(-100,101):
    t=F(i,37); v=[(1-t*t)/(1+t*t),2*t/(1+t*t)]
    Q=[[x*y for y in v] for x in v]; RP=add(scale(2,P),scale(-1,I)); RQ=add(scale(2,Q),scale(-1,I)); U=mul(RQ,RP); Ui=mul(RP,RQ)
    check(mul(U,Ui)==I)
    check(mul(P,add(U,Ui))==add(scale(4,mul(P,mul(Q,P))),scale(-2,P)))
print(f'PASS {count} exact rational checks (comparison algebra and bounds; not Lean kernel tests)')
