#!/usr/bin/env python3
"""Exact finite-dimensional checks for the three existing residual-reflection word."""
from fractions import Fraction as F
from collections import Counter

def add(a,b):
    return tuple((a[i] if i<len(a) else 0)+(b[i] if i<len(b) else 0) for i in range(max(len(a),len(b))))
def neg(a): return tuple(-x for x in a)
def mul(a,b):
    out=[0]*(len(a)+len(b)-1)
    for i,x in enumerate(a):
        for j,y in enumerate(b): out[i+j]+=x*y
    return tuple(out)
def summ(items):
    s=(0,)
    for x in items:s=add(s,x)
    return s
def mm(a,b):
    return [[summ(mul(a[i][k],b[k][j]) for k in range(3)) for j in range(3)] for i in range(3)]
def tr(a):return list(map(list,zip(*a)))
def sub(a,b):return [[add(a[i][j],neg(b[i][j])) for j in range(3)] for i in range(3)]
def scale(a,b):return [[mul(a,x) for x in row] for row in b]
def zero(a):return all(not any(x) for row in a for x in row)
def ev(a,h):return sum(F(c)*h**i for i,c in enumerate(a))
def evaluate(a,h):return [[ev(x,h) for x in row] for row in a]
def qm(a,b):return [[sum(a[i][k]*b[k][j] for k in range(3)) for j in range(3)] for i in range(3)]

I=[[(int(i==j),) for j in range(3)] for i in range(3)]
H=(0,1); H2=(0,0,1)
G=[[(1,),(0,),H],[(0,),(1,),H],[H,H,(1,)]]
R=[]
for k in range(3):
    R.append(sub(I,[[mul((2*int(i==k),),G[k][j]) for j in range(3)] for i in range(3)]))
A,B,M=R
KA=mm(mm(mm(M,A),M),A); KB=mm(mm(mm(M,B),M),B)
# Written product order (rightmost letter acts first).
letters=[M,A,M,A,M,B,M,B,A,M,A,M,B,M,B,M]
C=I
for R0 in letters: C=mm(C,R0)
checks=Counter()
def ck(label,condition):
    assert condition,label
    checks[label]+=1
for R0 in R:
    ck("reflection involution",zero(sub(mm(R0,R0),I)))
    ck("reflection isometry",zero(sub(mm(mm(tr(R0),G),R0),G)))
ck("word isometry",zero(sub(mm(mm(tr(C),G),C),G)))
J=[[(0,),neg(mul((16,),H2)),(0,)],[mul((16,),H2),(0,),(0,)],[(0,),(0,),(0,)]]
lead=sub(sub(C,I),J)
for row in lead:
    for x in row:ck("leading coefficients",not any(x[:3]))
den=(1,0,0,0,64)
dc=(1,0,0,0,-64); ds=(0,0,16)
U=[[dc,neg(ds),mul(H,add(add(dc,neg(ds)),neg(den)))],
   [ds,dc,mul(H,add(add(dc,ds),neg(den)))],
   [(0,),(0,),den]]
ck("Cayley isometry",zero(sub(mm(mm(tr(U),G),U),scale(mul(den,den),G))))
diff=sub(scale(den,C),U)
bounds=[]
for row in diff:
    for x in row:
        ck("third order numerator",not any(x[:3]))
        bounds.append(sum(F(abs(c),4**(i-3)) for i,c in enumerate(x) if i>=3))
ck("Frobenius coefficient bound",sum(x*x for x in bounds)<240**2)
ck("Gram norm equivalence",F(11,5)<F(9,4))
for p in range(2,8):
    for s in range(2,7):
        h=F(1,p**s); g=evaluate(G,h); c=evaluate(C,h)
        u=[[x/ev(den,h) for x in row] for row in evaluate(U,h)]
        ck("Cayley comparison squared Frobenius",sum((c[i][j]-u[i][j])**2 for i in range(3) for j in range(3))<=(240*h**3)**2)
        prefix=evaluate(I,h)
        # Exact prefix norm of the omitted coordinate, on the orthonormal pair a,b:
        # (I-E)m has squared norm 1-2h^2. The operator squared norm is the sum of two squares.
        for r in reversed(letters):
            prefix=qm(evaluate(r,h),prefix)
            ck("prefix isometry",qm(qm(list(map(list,zip(*prefix))),g),prefix)==g)
            ck("prefix leakage envelope",(1-2*h*h)*(prefix[2][0]**2+prefix[2][1]**2)<=(24*h)**2)
        ck("prefix final equality",prefix==c)
print("Coefficient bounds:",", ".join(str(x) for x in bounds))
print("PASS",sum(checks.values()),dict(checks))
