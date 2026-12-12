from fractions import Fraction as F
from itertools import product
from pathlib import Path
import sys
import sympy as S
sys.path.insert(0,str(Path(__file__).resolve().parent.parent/'RESEARCH_R228_P55_CLASSIFICATION'))
from R228_IndependentDirichlet import project

def scan(p,w):
    return next((i for i,c in enumerate(w) if c>=p),len(w))

def mode(p,a,t,w):
    if w[:len(t)]!=t or len(w)==len(t): return F(0)
    u=w[len(t):]; m=scan(p,u)
    return a[u[0]]*(1-F(1,p**m)) if m else F(0)

def constants(p,q):
    C=F(1,p); D=C*F(p-1,q-1)
    return C,D

counts=[0,0,0,0]
for p,q in [(2,3),(2,6),(3,4),(3,6),(4,5),(4,8),(5,7),(7,9)]:
    C,D=constants(p,q)
    def amp(n,c):
        s=D*F(1,p**(n+1))
        return (q-p)*s if c<p else -p*s
    def lift(w):
        return D+sum((amp(i,w[i])*(1-F(1,q**(len(w)-i))) for i in range(len(w)) if scan(p,w[:i])==i),F(0))
    H=lambda w:C*(1-F(1,p**scan(p,w)))+D*F(1,q**len(w))
    for n in range(4):
        assert sum(amp(n,c) for c in range(q))==0
        assert sum(amp(n,c)**2 for c in range(q))==D*D*F(q*(q-p),p)*F(1,p**(2*n))
        for w in product(range(q),repeat=n):
            assert lift(w)==H(w)
            flux=sum(H(w+(c,))-H(w) for c in range(q))
            if n: flux+=H(w[:-1])-H(w)
            assert flux==0
            counts[0]+=1
        edge=sum((H(w+(c,))-H(w))**2 for w in product(range(q),repeat=n) for c in range(q))
        # Actual edge energy, not Haar coefficient energy per layer: these are different!
        # Cancellation of the overlapping radial gradients gives the following expression.
        expected=C*C*(p-1)**2*F(1,p**(n+1))-D*D*(q-1)**2*F(1,q**(n+1))
        assert edge==expected,(p,q,n,edge,expected)
        counts[1]+=1
        B=D*D*F(q*(q-p),p)
        sq=B*F(1,p**n)*(F(1,q**(n+1))+F(q-1,q))
        assert sq<=F(1,2**(n+1))
        counts[2]+=1
    E=C*C*F((p-1)*(q-p),q-1)
    assert E==D*D*F(q-p,p-1) * F(q-1,1) # same expression
    for path in product(range(p),repeat=2):
        for i in range(2):
            for j in range(p-1):
                a=[F(0)]*p;a[j]=F(1);a[-1]=F(-1)
                for w in product(range(q),repeat=2):
                    assert mode(p,a,path[:i],path+w)-mode(p,a,path[:i],path)==a[path[i]]*F(1,p**(2-i))*(1-F(1,p**scan(p,w)))
                    counts[3]+=1
print('EXACT profile words, edge layers, form layers, signed inputs:',counts)
# Finite cuts: calculate q-projected gradients directly, then get the matrix using
# the finite p-energy Gram. No rank-one hypothesis in the elimination.
finite=0
for p,q,path in [(3,4,(0,)),(3,5,(2,)),(3,5,(2,1)),(4,6,(3,0)),(5,7,(1,))]:
    k=len(path); N=k+2; Us=[]; Vs=[]
    for i in range(k):
        for j in range(p-1):
            def terminal(w,i=i,j=j): return F(1 if w[i]==j else -1 if w[i]==p-1 else 0)
            U=project(p,N-i,path[:i],terminal);Us.append(U);Vs.append(project(q,N-k,path,U))
    def pair(U,V,ar,depth,root):
        return sum(((U(root+w+(c,))-U(root+w))*(V(root+w+(c,))-V(root+w)) for n in range(depth) for w in product(range(ar),repeat=n) for c in range(ar)),F(0))
    n=len(Us);G=S.Matrix(n,n,lambda i,j:pair(Us[i],Us[j],p,N,())); B=S.Matrix(n,n,lambda i,j:pair(Vs[i],Vs[j],q,N-k,path))
    A=G.inv()*B
    assert B.rank()==1 and A*A==A.trace()*A
    assert len(A.nullspace())==k*(p-1)-1
    finite+=1
    print('FINITE',p,q,path,'dimension',n,'lambda',A.trace())
print('EXACT independent Dirichlet cases:',finite)
# General balanced-block evaluation representer (energy norm).
for p in range(2,10):
    for c in range(p):
        e=S.Matrix([1 if j==c else S.Rational(-1,p-1) for j in range(p)])
        assert sum(e)==0 and S.Rational(p-1,p)*(e.dot(e))==1
        for j in range(p-1):
            u=S.eye(p)[:,j]-S.eye(p)[:,-1]
            assert S.Rational(p-1,p)*u.dot(e)==u[c]
print('EXACT balanced evaluation representers')
