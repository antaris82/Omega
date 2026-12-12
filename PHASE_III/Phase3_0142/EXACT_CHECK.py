from fractions import Fraction as Q
# A non-orthonormal rational principal-plane basis (e, Q'e-a e).
# Gram diag(1,a*delta), so no square-root arithmetic is hidden.
def mul(A,B):return [[sum(x*y for x,y in zip(row,col)) for col in zip(*B)] for row in A]
def sub(A,B):return [[x-y for x,y in zip(r,s)] for r,s in zip(A,B)]
def tr(A):return list(map(list,zip(*A)))
I=[[1,0],[0,1]];P=[[1,0],[0,0]];checks=0
for d in [Q(1,18)]+[Q(i,j) for j in range(2,30) for i in range(1,j)]:
 a=1-d;G=[[1,0],[0,a*d]];R=[[a,a*d],[1,d]];D=sub(R,P)
 for ok in [mul(R,R)==R,mul(G,R)==mul(tr(R),G),mul(D,D)==[[d,0],[0,d]],D[0][0]+D[1][1]==0,mul(mul(P,R),P)==[[a,0],[0,0]]]:
  assert ok;checks+=1
c=Q(4,5);d=Q(3,5)
for n in range(1,101):
 assert c**(2*n)+sum(d*d*c**(2*k) for k in range(n))==1;checks+=1
print(f'PASS: {checks} exact rational checks (conditional principal-plane and scalar energy model)')
