from fractions import Fraction as F
from itertools import combinations
from math import comb

checks = 0
def check(x):
    global checks
    assert x
    checks += 1

def matmul(A,B):
    return [[sum(a*b for a,b in zip(row,col)) for col in zip(*B)] for row in A]

def transpose(A): return list(map(list,zip(*A)))

for q in (2,3,4,8):
    D=[[F(int(i==j))-F(1,q) for j in range(q)] for i in range(q)]
    check(matmul(D,D)==D)
    check(transpose(D)==D)
    check(sum(D[i][i] for i in range(q))==q-1)
    for i,j in combinations(range(q),2):
        A=[[F(int(a==i and b==j)-int(a==j and b==i)) for b in range(q)] for a in range(q)]
        B=matmul(matmul(D,A),D)
        check(matmul(D,B)==B)
        check(matmul(B,D)==B)
        check(transpose(B)==[[-a for a in row] for row in B])
        check(sum(B[k][k] for k in range(q))==0)
    # Finite Haar spectral matrix off-diagonal entries by common prefix length.
    for N in range(1,7):
        lam=[(q-1)*q**n for n in range(N)]
        c=[lam[0]]+[lam[n]-lam[n-1] for n in range(1,N)]
        for k in range(N):
            value=-sum(F(c[j],q**(N-j)) for j in range(k+1))
            check(value<0)
            via=sum(F(lam[n])*(F(int(k>=n+1),q**(N-n-1))-F(int(k>=n),q**(N-n))) for n in range(N))
            check(value==via)
        check(sum((q-1)*q**n for n in range(N))==q**N-1)
        # Finite geometric partition and normalized prefix masses for integer inverse scale s>1.
        for s in (2,3,4):
            r=F(q)**(1-s)
            Z=sum((q-1)*r**n for n in range(N))
            check(Z==(q-1)*(1-r**N)/(1-r))
            for k in range(N):
                Zmu=sum(F((q-1)*q**(n-k),q**(s*n)) for n in range(k,N))
                check(Zmu==F(q)**(-s*k)*sum((q-1)*r**n for n in range(N-k)))
for q in (5,6,7,8,9):
    for tri in combinations(range(q),3):
        i,j,k=tri
        a,b=[t for t in range(q) if t not in tri][:2]
        p=list(range(q));p[i],p[j]=p[j],p[i];p[a],p[b]=p[b],p[a]
        inv=sum(p[x]>p[y] for x in range(q) for y in range(x+1,q))
        check(inv%2==0)
        check([p[t] for t in tri]==[j,i,k])
print(f'PASS {checks} exact finite identities/witness checks')
print('LIMIT: no Lean kernel check; no infinite operator, semigroup, GNS or physical interpretation test.')
