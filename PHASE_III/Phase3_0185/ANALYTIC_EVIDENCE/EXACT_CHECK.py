from fractions import Fraction as F
from random import Random
from collections import Counter
rng=Random(185); checks=Counter()
def check(tag,b):
    assert b,tag
    checks[tag]+=1
def dot(x,y):return sum(a*b for a,b in zip(x,y))
def en(x):return dot(x,x)
def tr(a):return list(map(list,zip(*a)))
def mm(a,b):return [[dot(x,y) for y in tr(b)] for x in a]
def mv(a,x):return [dot(r,x) for r in a]
def eye(n):return [[F(i==j) for j in range(n)] for i in range(n)]
def sub(a,b):return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def hh(v):return sub(eye(len(v)),[[2*x*y/en(v) for y in v] for x in v])
def inv2(a):
    d=a[0][0]*a[1][1]-a[0][1]*a[1][0]
    return [[a[1][1]/d,-a[0][1]/d],[-a[1][0]/d,a[0][0]/d]] if d else None
for k in range(1,65):
    t=F(k,17); c=(1-t*t)/(1+t*t); s=2*t/(1+t*t)
    x=[c,s]; y=[-c,c*c/s]; R=en(x); U=en(y); delta=s*s; A=c*c
    check('sharp_depletion',dot(x,y)==0 and x[0]+y[0]==0 and R*A==delta*U)
    for z in range(-5,6):
        y=[-s*z,c*z]; dp=c*c-(c+y[0])**2
        check('partial_depletion',dot(x,y)==0 and (dp<=0 or dp*dp<=4*delta*en(y)))
for c in [F(-3,4),F(1,3),F(-1,5),F(9,10)]:
    q=1-c*c
    for N in range(1,17):
        for h in [F(-7,3),F(1),F(5,2)]:
            a=-c*h; H=a+c*h;b=c*a-q*h
            check('port_sharp',H==0 and b==-h and a*a*q==c*c*q*h*h and q*h*h+a*a==b*b)
            train=[q*h*c**(N-1-j) for j in range(N)]
            h0=F(0);out=[]
            for a in train:out.append(c*a-q*h0);h0=a+c*h0
            check('matched_load',q*h0*h0==(1-c**(2*N))*en(train) and en(out)==c**(2*N)*en(train))
            h0=h;inp=[];out=[]
            for j in range(N):
                a=q*h0/c;inp.append(a);out.append(c*a-q*h0);h0=a+c*h0
            check('forced_dark',en(out)==0 and (q*h*h+en(inp))*c**(2*N)==q*h*h)
for _ in range(40):
    O=eye(4)
    for j in range(4):
        v=[F(rng.randint(-5,5)) for _ in range(4)]
        if en(v):O=mm(hh(v),O)
    A=[r[:2] for r in O[:2]];B=[r[2:] for r in O[:2]]
    L=[[],[]];P=eye(2)
    for N in range(1,6):
        L=[a+b for a,b in zip(mm(A,L),B)] if N>1 else B
        P=mm(A,P);G=mm(L,tr(L))
        check('gramian',G==sub(eye(2),mm(P,tr(P))))
        Gi=inv2(G)
        if Gi is None:continue
        r=[F(rng.randint(-5,5)),F(rng.randint(-5,5))];u=mv(tr(L),mv(Gi,r))
        check('minimum_energy',mv(L,u)==r and en(u)==dot(r,mv(Gi,r)))
        v=[F(rng.randint(-3,3)) for _ in u];proj=mv(tr(L),mv(Gi,mv(L,v)));z=[a-b for a,b in zip(v,proj)]
        check('kernel_orthogonality',mv(L,z)==[0,0] and dot(u,z)==0 and en([a+b for a,b in zip(u,z)])==en(u)+en(z))
        h=[F(0),F(0)];em=[]
        for j in range(N):
            v=mv(O,h+u[2*j:2*j+2]);h=v[:2];em+=v[2:]
        check('colligation_energy',h==r and en(u)==en(h)+en(em))
for a in range(-6,7):
    for b in range(-6,7):
        # active colligation: m1'=input,m2'=m1,out=m2
        m=[0,0];out=[]
        for u in [a,b]:out.append(m[1]);m=[u,m[0]]
        check('collective_exact_capture',m==[b,a] and out==[0,0] and en(m)==a*a+b*b)
        for u in [0,0]:out.append(m[1]);m=[u,m[0]]
        check('collective_release',m==[0,0] and out==[0,0,a,b])
for k,v in sorted(checks.items()):print(k,v,'PASS')
print('TOTAL',sum(checks.values()),'PASS (exact rational model checks; no Lean compilation)')
