"""Independent rational comparison checks; not a Lean or analytic-limit proof."""
from fractions import Fraction as F
from itertools import combinations, product
from random import Random
from math import ceil
n = 0
def check(x):
    global n
    assert x
    n += 1
# Tree four-point property, including repeated terminals and zero edges.
rng = Random(107)
for size in range(2, 15):
    dist = [[F(0) for _ in range(size)] for _ in range(size)]
    for i in range(1, size):
        p = rng.randrange(i); w = F(rng.randrange(0, 7), rng.randrange(1, 5))
        for j in range(i): dist[i][j] = dist[j][i] = w + dist[p][j]
    for a,b,c,d in product(range(size), repeat=4):
        s=sorted([dist[a][b]+dist[c][d],dist[a][c]+dist[b][d],dist[a][d]+dist[b][c]])
        check(s[1]==s[2])
# Glued first-level triangular cell: ground midpoint BC; verify exact inverse.
edges=[(0,3),(0,4),(3,4),(1,3),(1,5),(3,5),(2,4),(2,5),(4,5)]
L=[[F(0) for _ in range(6)] for _ in range(6)]
for i,j in edges:
    L[i][i]+=1;L[j][j]+=1;L[i][j]-=1;L[j][i]-=1
G=[[F(x,18) for x in row] for row in [[15,3,3,6,6],[3,11,1,4,2],[3,1,11,2,4],[6,4,2,8,4],[6,2,4,4,8]]]
for i,j in product(range(5),repeat=2):check(sum(L[i][k]*G[k][j] for k in range(5))==(i==j))
G=[r+[F(0)] for r in G]+[[F(0)]*6]
R=lambda i,j:G[i][i]+G[j][j]-2*G[i][j]
s=[R(0,1)+R(2,3),R(0,2)+R(1,3),R(0,3)+R(1,2)]
check(s==[F(35,18),F(31,18),F(31,18)])
check((s[0]-s[1])/4==F(1,18));check(F(3,5)*(s[0]-s[1])/4==F(1,30))
for a,b,c in product(range(-4,5),repeat=3):
    u,v,w=F(2*a+2*b+c,5),F(2*a+b+2*c,5),F(a+2*b+2*c,5)
    x=[a,b,c,u,v,w]
    for i in range(3,6):check(sum(L[i][j]*x[j] for j in range(6))==0)
    check(sum((x[i]-x[j])**2 for i,j in edges)==F(3,5)*((a-b)**2+(a-c)**2+(b-c)**2))
# Ternary profile nested along binary words. Orthogonal Haar layer comparison.
A=[F(1,8),F(1,8),-F(1,4)]
e=F(2,3)*sum(x*x for x in A); C=2*e
check(e==F(1,16));check(C==F(1,8))
for m in range(1,15):
    for N in range(1,20):
        partial=sum(2**j*F(1,4)**j*e for j in range(N))
        tail=C*F(1,2)**N
        check(partial+tail==C)
        cross=sum(2**j*F(1,2)**(m+2*j)*e for j in range(N))
        check(cross+F(1,2)**m*tail==F(1,2)**m*C)
lam=F(5,32);res=C*(1-lam);cross=C/4-C*C*F(5,16)
check(res==F(27,256));check(cross==F(27,1024));check(cross/res==F(1,4))
# Chebyshev powers: rational denominator bound for nonperiodic rotation.
a=F(-7,128);cs=[F(1),a]
for k in range(2,101):cs.append(2*a*cs[-1]-cs[-2])
for k,c in enumerate(cs[1:],1):
    check(-1<=c<1);check((128**k*c).denominator==1);check(1-c>=F(1,128**k))
for M in [8,16,32,64,100]:
    k=min(range(1,M+1),key=lambda j:1-cs[j]);check(2*(1-cs[k])<=F(7,M)**2)
# Finite signed cycle on a bilateral ladder; composition rightmost first.
for N in range(1,65):
    for j in range(-N-1,N+2):
        k,sgn=j,1
        for i in reversed(range(-N,N)):
            if k==i:k=i+1
            elif k==i+1:k=i;sgn=-sgn
        expected=j+1 if -N<=j<N else (-N if j==N else j)
        check((k,sgn)==(expected,1))
# Two probes: opposite preparations; fixed linear response, energy redistribution.
for s,t in product(range(-20,21),repeat=2):
    a,b=F(3*s-2*t,5),F(3*t-2*s,5)
    ap,bp=F(3*s+2*t,5),F(-3*t-2*s,5)
    check((a*a+ap*ap)/2==F(9*s*s+4*t*t,25))
    check(a*a-ap*ap==F(-24*s*t,25))
    check(s*s+t*t-a*a-b*b==F(12,25)*(s+t)**2)
check(F(1,25)==F(3-2,5)**2);check(F(3+2,5)**2==1)
# Orthogonal projection algebra model with three coordinate subspaces.
for a,b,c in product([0,1],repeat=3):
    if b<=a and c<=a and not b*c:check((2*a-1)*(2*b-1)*(2*c-1)==2*(a-b-c)-1)
print('PASS',n,'exact rational assertions')
