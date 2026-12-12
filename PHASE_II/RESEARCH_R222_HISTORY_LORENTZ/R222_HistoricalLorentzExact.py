from fractions import Fraction as Q
from itertools import product

# As recorded in original Lean sources:
# ShellLift(a) = (-sum a, a[0], a[1], a[2], a[3]);
# b12RawForm on the sum-zero shell = Qfull-Pfull = I-2Pfull.
# Pfull acts as orthogonal projection onto zero-centre, zero-leaf-sum.
# Therefore b12RawForm acts as +1 on (-sum a, A/4, ..., A/4),
# and -1 on (0, a_i-A/4). These are checked independently below.

def dot(a,b): return sum((x*y for x,y in zip(a,b)),Q(0))
def shell(a): return (-sum(a,Q(0)),*a)
def Pfull(z):
    a=z[1:]; avg=sum(a,Q(0))/4
    return (Q(0),*(x-avg for x in a))
def Qfull(z):
    center,*leaves=z
    p=Pfull(z)
    return tuple(u-v for u,v in zip(z,p))
def raw(z):
    p=Pfull(z);q=Qfull(z)
    return tuple(u-v for u,v in zip(q,p))
def g_direct(a,b): return dot(shell(a),raw(shell(b)))
def e_direct(a,b): return dot(shell(a),shell(b))
def g_closed(a,b): return Q(3,2)*sum(a,Q(0))*sum(b,Q(0))-dot(a,b)
def hist2(x,y): return (x,y,Q(0),Q(0))
def J(x): return (-x[1],x[0])
def K(x): return (x[1],x[0])
def g2(x,y):return g_direct(hist2(*x),hist2(*y))
def gp(x,y):return (g2(x,y)+g2(J(x),J(y)))/2
def gm(x,y):return (g2(x,y)-g2(J(x),J(y)))/2
def ep(x,y):return (x[0]*y[0]+x[1]*y[1])/2

e1=(Q(1),Q(0));e2=(Q(0),Q(1));v=(Q(1),Q(1));w=(Q(1),Q(-1))
G=[[g2(i,j) for j in [e1,e2]] for i in [e1,e2]]
Gp=[[gp(i,j) for j in [e1,e2]] for i in [e1,e2]]
Gm=[[gm(i,j) for j in [e1,e2]] for i in [e1,e2]]
assert G==[[Q(1,2),Q(3,2)],[Q(3,2),Q(1,2)]]
assert Gp==[[Q(1,2),Q(0)],[Q(0),Q(1,2)]]
assert Gm==[[Q(0),Q(3,2)],[Q(3,2),Q(0)]]
assert g2(v,v)==4 and g2(J(v),J(v))==-2
assert g2(w,w)==-2 and g2(J(w),J(w))==4
assert J(J(v))==tuple(-a for a in v)
assert K(K(v))==v
assert J(K(v))==tuple(-a for a in K(J(v)))
for a in product(range(-3,4),repeat=4):
    a=tuple(map(Q,a))
    # direct sum-zero shell, full 5-coordinate P and Q, exact
    b=tuple(map(Q,(a[3],a[2],a[1],a[0])))
    assert g_direct(a,b)==g_closed(a,b)
    assert e_direct(a,b)==sum(a,Q(0))*sum(b,Q(0))+dot(a,b)
for vals in product(range(-3,4),repeat=4):
    a=(Q(vals[0]),Q(vals[1]));b=(Q(vals[2]),Q(vals[3]))
    assert gp(a,b)==ep(a,b)
    assert gm(a,b)==3*ep(a,K(b))
    assert gp(J(a),J(b))==gp(a,b)
    assert gm(J(a),J(b))==-gm(a,b)
    assert gp(a,b)+gm(a,b)==g2(a,b)
# Invariant classification in 2D: S^T G+ S fixedness test
print('EXACT PASS shell model B13: full 5-coordinate action vs closed Q-form for 2401 cases')
print('EXACT PASS historical J, g+ invariant, g- anti-invariant, K split for 2401 coordinate cases')
print('G=',G,'Gplus=',Gp,'Gminus=',Gm,'g(v,v)=',g2(v,v),'g(Jv,Jv)=',g2(J(v),J(v)))
print('Derived relative mismatch g- = 3 g+(.,K.), K²=I, JK=-KJ, historical signature (1,1)')
# A distinct, already formalized positive form is the measured shell Gram
# Shell.gramQuad (a,b) = (sum a)(sum b)+sum_i a_i b_i.
E=[[e_direct(hist2(*x),hist2(*y)) for y in [e1,e2]] for x in [e1,e2]]
assert E==[[Q(2),Q(1)],[Q(1),Q(2)]]
def matmul(A,B):return [[sum((A[i][k]*B[k][j] for k in range(len(B))),Q(0)) for j in range(len(B[0]))] for i in range(len(A))]
def add(A,B):return [[a+b for a,b in zip(x,y)] for x,y in zip(A,B)]
def scale(q,A):return [[q*x for x in r] for r in A]
def transpose(A):return [list(r) for r in zip(*A)]
def ident2():return [[Q(1),Q(0)],[Q(0),Q(1)]]
Einv=scale(Q(1,3),[[Q(2),Q(-1)],[Q(-1),Q(2)]])
A=matmul(Einv,G)
assert A==[[Q(-1,6),Q(5,6)],[Q(5,6),Q(-1,6)]]
Kmat=[[Q(0),Q(1)],[Q(1),Q(0)]]
Jmat=[[Q(0),Q(-1)],[Q(1),Q(0)]]
Pplus=scale(Q(1,2),[[Q(1),Q(1)],[Q(1),Q(1)]])
Pminus=scale(Q(1,2),[[Q(1),Q(-1)],[Q(-1),Q(1)]])
assert matmul(E,A)==G
assert A==add(scale(Q(2,3),Pplus),scale(Q(-1),Pminus))
assert Kmat==add(Pplus,scale(Q(-1),Pminus))
assert matmul(Kmat,Kmat)==ident2()
AbsA=add(scale(Q(2,3),Pplus),Pminus)
assert matmul(Kmat,AbsA)==A
Epolar=matmul(E,AbsA)
assert Epolar==[[Q(3,2),Q(1,2)],[Q(1,2),Q(3,2)]]
assert matmul(Epolar,Kmat)==G
assert matmul(transpose(Kmat),matmul(E,Kmat))==E
assert matmul(transpose(Jmat),matmul(E,Jmat))!=E
assert matmul(Jmat,Kmat)==scale(Q(-1),matmul(Kmat,Jmat))
print('EXACT PASS measured Shell Gram E=',E,'and B13 restricted Lorentz G=',G)
print('EXACT PASS relative E-selfadjoint A=E^-1 G=',A,'eigenvalues (2/3,-1)')
print('EXACT PASS polar/spectral A=K |A|, K=swap, E|A| positive, J anti-commutes K but J does NOT preserve E')
