from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import sympy as S
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'RESEARCH_R228_P55_CLASSIFICATION'))
from R228_IndependentDirichlet import project

# Arbitrary balanced test amplitudes in each block, including the zero-feed case.
def energy(p,a,b): return F(p-1,p)*sum(x*y for x,y in zip(a,b))
def rep(p,c): return [F(1) if j==c else F(-1,p-1) for j in range(p)]
checks=0
for p in range(2,9):
    for c in range(p):
        v=rep(p,c)
        assert sum(v)==0 and energy(p,v,v)==1
        for A in product(range(-1,2),repeat=p-1):
            a=tuple(A)+(-sum(A),)
            assert energy(p,a,v)==a[c]
            checks+=1
assert energy(3,[0,1,-1],[0,1,-1])>0 and energy(3,[0,1,-1],rep(3,0))==0
print('EXACT balanced evaluation cases',checks)
# Test the path norm recurrence and the eigenvalue in rational arithmetic.
c=0
for p in range(2,15):
    for q in range(p,22):
        L=F(0); e=F(p-1,p*p)*F(q-p,q-1)
        for k in range(1,13):
            L=F(1,p*p)*L+1
            assert L==sum(F(1,p**(2*j)) for j in range(k))
            lam=L*e
            assert lam==F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
            assert (lam==0) == (p==q)
            c+=1
print('EXACT norm/eigenvalue cases',c)
# Independent finite graph elimination: arbitrary selected p-path, not just first-child path.
# Determine the actual finite p-energy metric and Q-projected bilinear matrix.
# Test every block of the finite p-space (including ancestor and nonancestor blocks).
# For finite cuts use the finite metric, not the infinite normalized representer.
def pair(U,V,ar,depth,root):
    return sum(((U(root+w+(c,))-U(root+w))*(V(root+w+(c,))-V(root+w)) for n in range(depth) for w in product(range(ar),repeat=n) for c in range(ar)),F(0))
for p,q,path,N in [(2,3,(1,0),3),(3,4,(2,),2),(3,5,(2,1),3),(3,3,(0,),2)]:
    k=len(path); Us=[]; Vs=[]; ws=[]
    for n in range(N):
        for w in product(range(p),repeat=n):
            for j in range(p-1):
                def terminal(v,j=j,n=n): return F(1 if v[n]==j else -1 if v[n]==p-1 else 0)
                U=project(p,N-n,w,terminal)
                Us.append(U);Vs.append(project(q,N-k,path,U));ws.append(w)
    dim=len(Us);G=S.Matrix(dim,dim,lambda i,j:pair(Us[i],Us[j],p,N,()));B=S.Matrix(dim,dim,lambda i,j:pair(Vs[i],Vs[j],q,N-k,path)); A=G.inv()*B
    anc=[i for i,w in enumerate(ws) if len(w)<k and path[:len(w)]==w]
    below=[i for i,w in enumerate(ws) if len(w)>=k and w[:k]==path]
    out=[i for i in range(dim) if i not in anc and i not in below]
    mid=A.extract(anc,anc)
    assert mid.rank()==(1 if p<q else 0)
    for i in anc:
        for j in below+out: assert A[j,i]==0 and A[i,j]==0
    for i in below: assert A[:,i]==S.eye(dim)[:,i]
    for i in out: assert A[:,i]==S.zeros(dim,1)
    lam=mid.trace()
    assert A*(A-S.eye(dim))*(A-lam*S.eye(dim))==S.zeros(dim)
    print('EXACT finite full compression',p,q,path,N,'dim',dim,'ancestor rank',mid.rank(),'finite lambda',lam)
