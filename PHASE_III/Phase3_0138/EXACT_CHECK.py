from fractions import Fraction as F

def mul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]
def tr(A): return [list(row) for row in zip(*A)]
def sub(A,B): return [[a-b for a,b in zip(x,y)] for x,y in zip(A,B)]
W=[[F(-3,5),F(4,5)],[F(4,5),F(3,5)]]
I=[[1,0],[0,1]]; L=[[1,0],[0,2]]; G=[[1,0],[0,F(1,2)]]
assert mul(W,W)==mul(tr(W),W)==I
assert sub(mul(L,W),mul(W,L))==[[0,F(-4,5)],[F(4,5),0]]
assert mul(mul(tr(W),G),W)==[[F(17,25),F(-6,25)],[F(-6,25),F(41,50)]]
assert W[0][1]**2==W[1][0]**2==F(16,25)
T=[[v*v for v in row] for row in W]
checks=4
for k in range(26):
    p=F(k,25);v=[[p],[1-p]]
    for n in range(17):
        assert v[0][0]==F(1,2)+(p-F(1,2))*F(-7,25)**n
        assert sum(x[0] for x in v)==1
        v=mul(T,v);checks+=2
print(f'PASS {checks} exact rational checks (plane and comparison channel; not a kernel test).')
