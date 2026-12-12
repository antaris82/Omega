from fractions import Fraction as Q
from random import Random
rng=Random(328); checks=0
def check(p):
    global checks
    assert p
    checks+=1
def circle(s):
    z=1/(1+s*s)
    return -2*s*z,(1-s*s)*z,z
def J(sig,v):
    return [q for i,e in enumerate(sig) for q in (-e*v[2*i+1],e*v[2*i])]
def G(i,j,a,d,v):
    out=v.copy();out[i]=a*v[i]-d*v[j];out[j]=d*v[i]+a*v[j];return out
def D(sig,v):
    return [q for i,e in enumerate(sig) for q in (v[2*i],e*v[2*i+1])]
def T(sig,n,a,d,v):
    i,j=2*n+1,2*n+2
    return D(sig,G(i,j,a,d,J([1]*len(sig),G(i,j,a,-d,D(sig,v)))))
def dot(v,w):return sum(a*b for a,b in zip(v,w))
def dist(v,w):return sum((a-b)**2 for a,b in zip(v,w))
def unit(m,j):return [Q(i==j) for i in range(m)]
def score(f,w,m):return sum(w[i]*w[j]*f(unit(len(w),i))[j]**2 for i in range(m) for j in range(m))
for i in range(-24,25):
    s=Q(i,12);a,d,z=circle(s)
    check(a*a+d*d==1);check(0<z<=1)
    for j in range(-24,25):
        t=Q(j,12);b,e,y=circle(t);h=(a-b)**2+(d-e)**2
        check(h==4*(s-t)**2*z*y);check(h<=4*(s-t)**2)
check(circle(Q(-1))[:2]==(1,0));check(circle(Q(1))[:2]==(-1,0));check(circle(Q(0))[:2]==(0,1))
for _ in range(90):
    N=rng.randint(3,10);m=2*N;sig=[rng.choice([-1,1]) for _ in range(N)];tau=[rng.choice([-1,1]) for _ in range(N)]
    v=[Q(rng.randint(-8,8),rng.randint(1,5)) for _ in range(m)];w=[Q(rng.randint(-8,8),rng.randint(1,5)) for _ in range(m)]
    debt=1
    for n in range(N-1):
        stage=tau[:n]+[sig[n]*debt]+sig[n+1:]
        debt*=sig[n]*tau[n];nextstage=tau[:n+1]+[sig[n+1]*debt]+sig[n+2:]
        def F(s,v):
            a,d,_=circle(s)
            return T(stage,n,a,d,v) if debt==-1 else J(stage,v)
        check(F(Q(-1),v)==J(stage,v));check(F(Q(1),v)==J(nextstage,v))
        for s in [Q(-1),Q(-2,3),Q(0),Q(2,3),Q(1)]:
            fv=F(s,v);fw=F(s,w);check(dot(fv,fw)==dot(v,w));check(F(s,fv)==[-x for x in v]);check(dot(fv,w)==-dot(v,fw))
            for r in range(n+1):
                pv=v[:2*r]+[Q(0)]*(m-2*r);check(F(s,pv)==J(tau,pv));check(dist(fv,J(tau,v))<=4*dist(v,pv))
for m in (4,6,8,10,12):
    sig=[1]*(m//2);w=[Q(1,(i+2)*(i+3)) for i in range(m)];base=lambda v:J(sig,v)
    for s in [Q(-1),Q(-2,3),Q(0),Q(2,3),Q(1),Q(4,3)]:
        a,d,_=circle(s);f=lambda v:T(sig,0,a,d,v)
        diff=2*d*d*(w[0]-w[3])*(w[1]-w[2]);check(diff>=0)
        for k in range(4,m+1):check(score(base,w,k)-score(f,w,k)==diff)
    for a,d in [(Q(2),Q(3)),(Q(0),Q(0)),(Q(-1),Q(2))]:
        f=lambda v:T(sig,0,a,d,v);diff=score(base,w,4)-score(f,w,4)
        for k in range(4,m+1):check(score(base,w,k)-score(f,w,k)==diff)
# r>n really can violate the prefix-bound hypothesis.
v=unit(6,0);sig=[1,1,1];tau=[-1,1,1];check(dist(T(sig,0,Q(0),Q(1),v),J(tau,v))>0);check(dist(v,v)==0)
print(f'PASS {checks} exact rational finite-model assertions; no Lean execution or universal proof.')
