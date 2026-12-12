from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sympy as S
# R228 actual table: -2t on all labels, plus qt on 0,1.
for q in (4,6):
    B=F(q*(q-2),8*(q-1)**2)
    for n in range(21):
        t=F(1,4*(q-1)*2**n)
        A=[-2*t+(q*t if c<2 else 0) for c in range(q)]
        assert sum(A)==0 and sum(x*x for x in A)==B*F(1,4**n)
        form=2**n*sum(x*x for x in A)*(F(1,q**(n+1))+F(q-1,q))
        assert form<=B*F(1,2**n)
    for i in range(12):
        for j in range(i,22):
            explicit=sum(B*F(1,2**n)*(F(1,q**(n+1))+F(q-1,q)) for n in range(i,j))
            closed=B*(2*F(q-1,q)*(F(1,2**i)-F(1,2**j))+F(2,2*q-1)*(F(1,(2*q)**i)-F(1,(2*q)**j)))
            assert explicit==closed<=2*B*F(1,2**i)<=F(1,2**i)
    # Finite sum of ancestor blocks, not direct substitution of closed lift.
    C=F(1,2) if q==4 else F(5,16)
    factor=2*C
    def lift(w):
        out=C/F(q-1)
        for n,c in enumerate(w):
            if any(a>=2 for a in w[:n]): break
            t=F(1,4*(q-1)*2**n)
            amp=factor*((q-2)*t if c<2 else -2*t)
            out+=amp*(1-F(1,q**(len(w)-n)))
        return out
    count=0
    for N in range(7):
        for w in product(range(q),repeat=N):
            m=next((i for i,c in enumerate(w) if c>=2),N)
            inp=C*(1-F(1,2**m)); val=lift(w)
            assert val==inp+C/F(q-1)*F(1,q**N)
            count+=1
    print('q',q,'coefficient',B,'exact finite lift words',count)
# binary return estimates: compute via independently evaluated finite ancestor sums
for N in range(13):
    for w in product(range(2),repeat=N):
        e=F(1,2**N)
        W=F(0) if not w else (1 if w[0]==0 else -1)*(1-e)
        W0=F(0) if N<2 or w[0]!=0 else (1 if w[1]==0 else -1)*(1-2*e)
        eta=W/4+W0/2
        for q,k,C,L,U,gauge in [(4,1,F(1,2),F(1,6),W,F(1)),(6,2,F(5,16),F(1,4),eta,F(1,4))]:
            inside=N>=k and w[:k]==(0,)*k
            val=C*(1-F(1,2**(N-k))+F(1,q-1)*(F(1,q**(N-k))-1)) if inside else F(0)
            err=val-L*(U+gauge)
            if q==4:
                expected=-F(5,6)*e+F(1,6)*F(1,4**(N-1)) if inside else -e/6
            else:
                expected=(-F(15,16)*e+F(1,16)*F(1,6**(N-2)) if inside else (-F(3,16)*e if w and w[0]==0 else -e/16))
            assert err==expected and err*err<=e*e
print('EXACT: 16382 binary return-trace checks; rational model, not Lean')
e,t,a,d=S.symbols('e t a d');assert S.expand(-2*e*t+e*a+e*d-e*(-2*t+a+d))==0
assert S.expand((e*t)**2-e**2*t**2)==0
