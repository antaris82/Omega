from fractions import Fraction as F
from itertools import product

def W(w):
    return F(0) if not w else (1 if w[0]==0 else -1)*(1-F(1,2**len(w)))
def eta(w):
    return W(w)/4+(W(w[1:])/2 if w and w[0]==0 else 0)

checks=0
for q,depth,C,l,mode,offset in [(4,1,F(1,2),F(1,6),W,F(1,6)),(6,2,F(5,16),F(1,4),eta,F(1,16))]:
    for n in range(2,13):
        for w in product(range(2),repeat=n):
            # Reconstruct the projected trace using the closed lift and its exterior gauge.
            inside=w[:depth]==(0,)*depth
            v=C*(1-F(1,2**(n-depth)))+C/F(q-1)*(F(1,q**(n-depth))-1) if inside else F(0)
            error=v-l*mode(w)-offset
            # The new proof uses a common, deliberately non-sharp modulus k+2.
            assert error**2<=F(1,2**(n-2)),(q,w,error)
            checks+=1
            assert error**2<=F(1,2**n)**2,(q,w,error)
    # A too-small bound at the first allowed level is not valid.
    w=(1,)*2
    err=-l*mode(w)-offset
    assert err!=0 and err**2>F(1,2**20)
print('EXACT: return bounds',checks,'words; two overstrong bound counterexamples')
# Rational coordinates on (U, Z=QU-lambda U), conditional on angle-mode equations.
def mul(A,B):return tuple(tuple(sum((A[i][k]*B[k][j] for k in range(2)),F(0)) for j in range(2)) for i in range(2))
I=((F(1),F(0)),(F(0),F(1)))
for l in (F(1,6),F(1,4)):
    P=((F(1),F(0)),(F(0),F(0)))
    Q=((l,l*(1-l)),(F(1),1-l))
    assert mul(Q,Q)==Q
    T=mul(tuple(tuple(2*P[i][j]-I[i][j] for j in range(2)) for i in range(2)),tuple(tuple(2*Q[i][j]-I[i][j] for j in range(2)) for i in range(2)))
    A=I
    for n in range(1,33):
        A=mul(T,A)
        assert (A==I)==(l==F(1,4) and n%3==0)
print('EXACT: 64 matrix powers on the two algebraic mode models; not a kernel or global spectrum check')
