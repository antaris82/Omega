from fractions import Fraction as F
from ESCAPE_CERT import NUM, SCALE, determinant

def transpose(a): return list(map(list,zip(*a)))
def mul(a,b): return [[sum(x*y for x,y in zip(r,c)) for c in zip(*b)] for r in a]
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def sub(a,b): return [[x-y for x,y in zip(r,s)] for r,s in zip(a,b)]
def inv(a):
 n=len(a); b=[list(map(F,r))+e for r,e in zip(a,eye(n))]
 for i in range(n):
  k=next(k for k in range(i,n) if b[k][i]); b[k],b[i]=b[i],b[k]; p=b[i][i]; b[i]=[x/p for x in b[i]]
  for k in range(n):
   if k!=i:
    p=b[k][i]; b[k]=[x-p*y for x,y in zip(b[k],b[i])]
 return [r[n:] for r in b]
A=mul(transpose(NUM),NUM)
M=[[201*x-10*SCALE**2*(i==j) for j,x in enumerate(r)] for i,r in enumerate(A)]
minors=[determinant([r[:n] for r in M[:n]]) for n in range(1,5)]
assert all(x>0 for x in minors); print('gamma=10/201, exact leading minors:',minors)
C=[[F(2,3),0,F(-44449,196830),0],[0,F(2,3),F(98993,393660),0],[0,0,F(-23,6561),0],[0,0,F(-10784,32805),0]]
Ct=transpose(C); G=sub(eye(4),mul(Ct,C)); Gi=inv(G)
assert Gi[2][2]==F(28697814000,19695447689)
K=mul(mul(Ct,inv(sub(eye(4),mul(C,Ct)))),C)
assert sub(Gi,eye(4))==K
print('PASS two-round exact inverse and four-mode correction',Gi[2][2])
