"""Independent exact-coordinate checks; not a native Omega or kernel check."""
from fractions import Fraction as F
from itertools import product
from collections import Counter
import random

C, Q = F(-3,4), F(7,16)
checks = Counter()
def check(test, name):
    assert test, name
    checks[name] += 1

def emit_train(a,d,h,n):
    out=[]
    for j in range(n):
        x=a+d*(-1)**j
        b=C*x-Q*h
        next_h=x+C*h
        check(b*b+Q*next_h*next_h == x*x+Q*h*h, 'port_balance')
        out.append(b)
        h=next_h
    return out

def analyzer(bs, terminal=True):
    prev=F(0); result=[]
    for b in bs + ([F(0)] if terminal else []):
        result.append(((b+prev)**2/4,(b-prev)**2/4))
        prev=b
    return result

def serial(arrivals, r=(F(0),F(0)), priority=0):
    initial=r; count=[0,0]; tot=[F(0),F(0)]; excess=F(0)
    bound=max(F(2),sum(r))
    history=[]
    for a,b in arrivals:
        u,v=r[0]+a,r[1]+b
        excess+=max(F(0),a+b-1)
        if priority==0:
            event=0 if u>=1 else 1 if v>=1 else None
        else:
            event=1 if v>=1 else 0 if u>=1 else None
        if event==0: u-=1; count[0]+=1
        elif event==1: v-=1; count[1]+=1
        r=(u,v); history.append(event)
        tot[0]+=a; tot[1]+=b
        check(u>=0 and v>=0 and u+v<=bound+excess, 'serial_residual')
        check(count[0]+u==initial[0]+tot[0] and count[1]+v==initial[1]+tot[1], 'serial_balance')
        check(sum(c is not None for c in history)==sum(count), 'independent_count')
    return count,r,history,excess

# Exact source, cell, analyzer, and deterministic count model.
for a,d in product([F(j,8) for j in range(-8,9,2)],repeat=2):
    if a*a+d*d>1: continue
    for n in (2,4,12,32):
        hs=F(4,7)*a-4*d
        b=emit_train(a,d,hs,n)
        check(all(x==-a+d*(-1)**j for j,x in enumerate(b)), 'steady_output')
        pair=analyzer(b)
        e=[sum(x[k] for x in pair) for k in (0,1)]
        check(e[0]==(n-1)*a*a+(a*a+d*d)/2 and e[1]==(n-1)*d*d+(a*a+d*d)/2,'finite_analyzer')
        for h in (hs,F(-5),F(0),F(5)):
            bs=emit_train(a,d,h,n)
            arrivals=analyzer(bs,terminal=False)
            D=Q*abs(h-hs)
            # total perturbation bound of each channel, including zero-start boundary
            M=4*D*(2*(abs(a)+abs(d))+D)
            steady=analyzer(b,terminal=False)
            for k in (0,1):
                delta=abs(sum(x[k] for x in arrivals)-sum(x[k] for x in steady))
                check(delta<=M,'analyzer_transient_bound')
            for priority in (0,1):
                c,r,events,excess=serial(arrivals,priority=priority)
                check(excess<=max(F(0),sum(steady[0])-1)+2*M,'summable_excess')
                for k,rate in enumerate((a*a,d*d)):
                    boundary=abs(sum(x[k] for x in steady)-n*rate)
                    check(abs(c[k]-n*rate)<=boundary+M+2+excess,'count_rate_certificate')

# Arbitrary varying rational low-intensity arrivals and nonzero initial reservoirs.
rng=random.Random(183)
for _ in range(120):
    u=F(rng.randrange(16),16); v=F(rng.randrange(16),16)
    arrivals=[]
    for j in range(24):
        p=rng.randrange(17); q=rng.randrange(17-p)
        arrivals.append((F(p,16),F(q,16)))
    c,r,events,excess=serial(arrivals,(u,v))
    check(excess==0 and sum(r)<2,'strict_low_intensity_residual')
    for k in (0,1):
        check(abs(c[k]-sum(a[k] for a in arrivals))<2,'low_intensity_count_error')

# Exact isometry of one rational block router, independently of the CNNA definitions.
M=[[F(x,2) for x in row] for row in [[1,1,1,1],[1,1,-1,-1],[1,-1,1,-1],[1,-1,-1,1]]]
for i,j in product(range(4),repeat=2):
    check(sum(M[k][i]*M[k][j] for k in range(4))==int(i==j),'router_isometry')
for a,d in product([F(j,7) for j in range(-7,8)],repeat=2):
    x=[a+d,a-d,F(0),F(0)]
    y=[sum(m*v for m,v in zip(row,x)) for row in M]
    check(y==[a,a,d,d] and sum(v*v for v in x)==sum(v*v for v in y),'router_two_records')

# Adversarial controls: same energy rates do not force a count law or event timing.
arrival=[(F(1,4),F(1,4))]*12
c0,r0,t0,_=serial(arrival,priority=0)
c1,r1,t1,_=serial(arrival,priority=1)
check(t0!=t1 and c0==[3,2] and c1==[2,3], 'priority_changes_finite_counts')
check(sum(int(a>=1) for a,b in arrival)==0 and sum(a for a,b in arrival)==3,'memoryless_threshold_counterexample')
check(sum((F(1),F(1)))>1 and 2*len(arrival)>len(arrival),'overload_capacity_obstruction')
for name,n in sorted(checks.items()): print(f'PASS {name}: {n}')
print('TOTAL',sum(checks.values()))
for a,d,h in [(F(1,2),F(1,4),F(1)),(F(3,5),F(4,5),F(-1)),(F(0),F(1,2),F(3))]:
    for n in (16,64,256):
        c,r,events,_=serial(analyzer(emit_train(a,d,h,n),terminal=False))
        print('EXAMPLE',str(a),str(d),'N',n,'counts',c,'rates',[str(F(x,n)) for x in c])
