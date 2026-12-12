#!/usr/bin/env python3
"""Exact polynomial axis and primitive two-letter denominator checks, comparison model only."""
from pathlib import Path
from fractions import Fraction as F
import runpy,io,contextlib
from collections import Counter
with contextlib.redirect_stdout(io.StringIO()):
    old=runpy.run_path(str(Path(__file__).resolve().parent.parent/'Phase3_0112/EXACT_CHECK.py'))
add,neg,mul,summ,mm,tr,sub,scale,zero,ev,evaluate,qm=(old[x] for x in ('add','neg','mul','summ','mm','tr','sub','scale','zero','ev','evaluate','qm'))
I,G,C,letters=(old[x] for x in ('I','G','C','letters'))
checks=Counter()
def ck(label,condition):
    assert condition,label
    checks[label]+=1
def eq(a,b):return not any(add(a,neg(b)))
H=(0,1); N=(1,0,0,0,-16,0,32); D=(1,0,-8,0,16); v=[[(0,2,0,-4),(0,),(0,)],[(0,2,0,-4),(0,),(0,)],[D,(0,),(0,)]]
ck('fixed axis polynomial',zero(sub(mm(C,v),v)))
ck('axis norm polynomial',eq(mm(mm(tr(v),G),v)[0][0],N))
trace=summ(C[i][i] for i in range(3))
ck('trace polynomial',eq(trace,add((3,),mul((0,0,0,0,-256),mul((1,0,-2),N)))))
# Convert horizontal coordinates: x=u0+h*u2, y=u1+h*u2.
K=(0,3,0,-12,0,16); L=(0,1,0,-4); M=(0,3,0,-8)
patterns=[(K,K),(L,L),(L,neg(L)),(M,H),(M,neg(H)),(H,neg(M)),(neg(H),neg(M)),(L,neg(L)),(neg(L),neg(L)),(neg(L),L),(neg(M),neg(H)),(neg(M),H),(neg(H),M),(H,M),(neg(L),L),(L,L),(K,K)]
prefix=I
for j,(x,y) in enumerate(patterns):
    u=mm(prefix,v)
    ck('prefix axis x',eq(add(u[0][0],mul(H,u[2][0])),x))
    ck('prefix axis y',eq(add(u[1][0],mul(H,u[2][0])),y))
    if j<16:prefix=mm(letters[15-j],prefix)
# Orthogonal-basis skew entry: D_21-D_12, where D=TCT^-1.
orient=add(add(C[1][0],mul(H,C[2][0])),neg(add(C[0][1],mul(H,C[2][1]))))
ck('positive orientation polynomial',eq(orient,mul((0,0,32),mul(mul((1,0,-4),D),mul((1,0,-2),(1,0,4,0,-16))))))
# Norm of projected axes, and uniform all-n estimate sampled exactly.
for p in range(2,8):
    for s in range(2,6):
        h=F(1,p**s); n2=ev(N,h); k=ev(K,h); delta2=2*k*k/n2
        ck('axis nonzero',n2>0)
        ck('trace range',2<ev(trace,h)<3)
        ck('uniform rational envelope',4*delta2<=F(384,5)*h*h)
        for x,y in patterns:ck('prefix axis tilt domination',ev(x,h)**2+ev(y,h)**2<=2*k*k)
        c=evaluate(C,h); prefix=evaluate(I,h); prefixes=[prefix]
        for r in reversed(letters):prefix=qm(evaluate(r,h),prefix);prefixes.append(prefix)
        z=evaluate(I,h)
        for n in range(5):
            for f in prefixes:
                w=qm(f,z)
                ck('all-vector prefix sample',(1-2*h*h)*(w[2][0]**2+w[2][1]**2)<=min(F(1),4*delta2))
            z=qm(c,z)
# Exact denominator restriction for two fixed binary/ternary primitive anchors.
# trace target denominator 2^(12s-14), primitive trace denominator 2^(2k-1).
# Recurrence for traces of powers, P_0=2,P_1=t,P_(n+1)=t P_n-P_(n-1).
for s in range(2,65):
    h=F(1,2**s); target=ev(trace,h)-1; d=12*s-14
    ck('target denominator',target.denominator==2**d)
    matches=[]
    for e in range(1,d+1,2):
        if d%e:continue
        k=(e+1)//2; n=d//e; t=4*F(1,6)*(1-F(1,4**k))-2
        ck('primitive denominator',t.denominator==2**e)
        a,b=F(2),t
        for _ in range(1,n):a,b=b,t*b-a
        ck('power denominator',b.denominator==2**d)
        if b==target:matches.append((k,n))
    ck('bounded trace comparison',matches==([(1,10)] if s==2 else []))
    if matches:print('Trace match only (not operator synthesis):',s,matches)
print('PASS',sum(checks.values()),dict(checks))
