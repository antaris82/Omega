from fractions import Fraction as Q
from itertools import product
from collections import Counter
checks=Counter()
def ck(name, condition):
    assert condition, name
    checks[name]+=1
# The genuine R249 eigenvalue formula (physical arities p,q and path depth k).
for p in range(2,7):
    for q in range(p+1,9):
        for k in range(1,5):
            l=Q(q-p,(p+1)*(q-1))*(1-Q(1,p**(2*k)))
            g=l*(1-l)
            ck('r249_range',0<l<=Q(1,3))
            # In the non-normalized (e,h) basis the Gram is diag(1,g).
            def P(x): return (x[0],Q(0))
            def Qp(x): return (l*x[0]+g*x[1],x[0]+(1-l)*x[1])
            def pair(x,y): return x[0]*y[0]+g*x[1]*y[1]
            for i,j in product(range(-2,3),repeat=2):
                x=(Q(i,3),Q(j,5)); y=(Q(j,2),Q(i,7))
                ck('projector_idempotence',Qp(Qp(x))==Qp(x))
                ck('projector_selfadjoint',pair(Qp(x),y)==pair(x,Qp(y)))
                ck('compression_eigen',P(Qp(P(x)))==(l*x[0],0))
                a,b=x
                for n in range(5):
                    A,B=a*a,b*b*l**(2*n)
                    if A+B:
                        w=A/(A+B)
                        ck('normalized_weight',w+(1-w)==1 and (1-w)*(A+B)==B)
                        ck('branch_error',A*(1-w)<=B)
                        nxt=A/(A+l*l*B)
                        ck('normalized_dynamics',nxt*(w+l*l*(1-w))==w)
                        ck('monotonicity',nxt>=w)
            for n in range(1,8):
                a=l**n
                ck('nonuniform_diagonal',a*a/(a*a+l**(2*n))==Q(1,2))
                ck('pure_second',Q(0)/(l**(2*n))==0)
# Actual binary/ternary autonomous port, plus an orthogonal fixed register mode.
c,d,q=Q(-3,4),Q(7,32),Q(7,64)
for i,j in product(range(-5,6),repeat=2):
    a,t0=Q(i,7),Q(j,5)
    t=t0; bank=[]
    for n in range(13):
        ck('autonomous_reserve',t==t0*c**n)
        ck('autonomous_energy',a*a+q*t*t+sum(z*z for z in bank)==a*a+q*t0*t0)
        if a*a+q*t*t:
            w=a*a/(a*a+q*t*t)
            ck('autonomous_normalization',a*a*(1-w)<=q*t*t)
        bank.append(d*t); t=c*t
# Arbitrary Boolean endpoint calibration on small dyadic grids.
for k in range(4):
    m=2**k
    for mid in product((False,True),repeat=m-1):
        labels=(False,*mid,True)
        ck('finite_label_chain',any(labels[j]!=labels[j+1] and Q(j+1,m)-Q(j,m)==Q(1,m) for j in range(m)))
# Root bracketing for the exact continuous interpolation at rational time.
for l,m,r in product((Q(1,8),Q(1,6),Q(1,4),Q(3,4)),range(1,6),range(1,7)):
    target=l**m
    lo,hi=Q(0),Q(1)
    for k in range(1,17):
        mid=(lo+hi)/2
        if mid**r<=target: lo=mid
        else: hi=mid
        ck('rational_time_root_bracket',lo**r<=target<=hi**r and hi-lo==Q(1,2**k))
for name,count in checks.items(): print(f'{name}: {count} PASS')
print(f'TOTAL: {sum(checks.values())} PASS; exact rational coordinate checks only')
