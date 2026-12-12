from fractions import Fraction as F
from itertools import product
from pathlib import Path
import re,sympy as s
D=Path(__file__).resolve().parent
src=(D/'R244_BinaryQ.lean').read_text()
checks=0
for line in src.splitlines():
    if not line.startswith('private theorem r244_alg_'):continue
    _,eq=line.split(') : ',1); l,r=eq.removesuffix(' :=').split(' = ')
    parse=lambda x:s.sympify(x.replace('𝟙','1').replace('𝟘','0'),locals={c:s.Symbol(c) for c in 'm h c n l d'.split()})
    assert s.expand(parse(l)-parse(r))==0,line
    checks+=1
assert checks==4
# Independently evaluate the actual binomial-style lift and rebased trace on binary words.
count=0
for q in range(3,33):
    C=F(1,2*(q-1));h=F(1,2);l=h*C*(q-2)
    assert C+2*l==h and 0<l<F(1,4)
    assert (q-1)*(4*l-2)==-q
    assert (-q)*(-1)+(q-1)*(-1)==1
    for N in range(1,10):
        for w in product(range(2),repeat=N):
            j=N-1;e=F(1,2**j)
            W=(1 if w[0]==0 else -1)*(1-F(1,2**N))
            # Sum of the blocks on the binary chain, independent of the closed lift expression.
            QW=sum((C*F(1,2**(n+1))*(q-2)*(1-F(1,q**(j-n)))) for n in range(j)) if w[0]==0 else F(0)
            err=QW-l*W-l
            target=-h*(1-l)*e+C*F(1,q**j) if w[0]==0 else -l*F(1,2**N)
            assert err==target,(q,w,err,target)
            assert abs(err)<=e
            count+=1
    # Exact recurrence for scaled traces, not a proof of the Haar mode equation.
    A=-q;D0=q-1;u,v=2,A
    import math
    for n in range(1,101):
        assert math.gcd(v,D0)==1
        assert v!=2*D0**n
        u,v=v,A*v-D0**2*u
print('EXACT:',checks,'source scalar identities;',count,'binary return cases; 3000 scaled trace checks')
