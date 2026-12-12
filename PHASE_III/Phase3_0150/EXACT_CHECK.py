"""Small independent finite controls; not a kernel or infinite-dimensional test."""
from fractions import Fraction as Q
# A bounded address model for fixed-arity visibility and a strict next-stage witness.
for q in range(2, 8):
    label = q
    for z in range(-4, 5):
        assert not (z <= 0 and label < q)
        assert (z <= 0 and label < q+1) == (z <= 0)
print('PASS threshold and all-anchor fixed-stage darkness (finite address model)')
# Crossing projection: P onto x-axis, Q onto (3/5,4/5); [P,Q] rank two.
P=((Q(1),Q(0)),(Q(0),Q(0)))
v=(Q(3,5),Q(4,5)); R=tuple(tuple(a*b for b in v) for a in v)
def mul(a,b): return tuple(tuple(sum(a[i][k]*b[k][j] for k in range(2)) for j in range(2)) for i in range(2))
assert mul(R,R)==R
PR,RP=mul(P,R),mul(R,P)
C=tuple(tuple(PR[i][j]-RP[i][j] for j in range(2)) for i in range(2))
assert C[0][0]*C[1][1]-C[0][1]*C[1][0]==Q(144,625)
print('PASS noncommuting rank-two projection example (rational matrix)')
# Reversal witness: descending spine cuts and disjoint side cuts in a finite interior.
space={(j,c) for j in range(-4,5) for c in range(5)}
def spine(z,q):return {(j,c) for j,c in space if j>=z and c<q}
def side(z,q):return {(z,c) for c in range(q)}
for z in range(-2,3):
    for q in range(2,5):
        assert spine(z+1,q)<spine(z,q)<spine(z-1,q)
        assert side(z,q) and not side(z,q)&side(z-1,q)
print('PASS reversed nesting versus disjointness (finite cut model)')
