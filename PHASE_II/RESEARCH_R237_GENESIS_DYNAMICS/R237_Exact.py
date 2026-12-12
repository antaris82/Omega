from pathlib import Path
from itertools import product
import re
import sympy as s
D=Path(__file__).resolve().parent
count=0
for f in sorted(D.glob('*.lean')):
    for line in f.read_text().splitlines():
        if not line.startswith('private theorem r237_alg_'): continue
        name, eq = line.split(') : ',1)
        left,right=eq.removesuffix(' :=').split(' = ')
        def parse(x): return s.sympify(x.replace('𝟙','1').replace('𝟘','0'),locals={c:s.Symbol(c) for c in 'abcdexyuvlrz'})
        assert s.expand(parse(left)-parse(right))==0,(f.name,name)
        count+=1
print('EXACT scalar statements',count)
I=s.eye(2); J=s.Matrix([[0,-1],[1,0]]); L=s.diag(1,-1); K=J*L
P=s.diag(1,0); Q=s.Matrix([[1,-s.sqrt(7)],[-s.sqrt(7),7]])/8
T=(2*P-I)*(2*Q-I); C=P*Q-Q*P
check=lambda M: all(s.simplify(x)==0 for x in M)
assert check(8*C-s.sqrt(7)*J)
assert check(T-T.inv()-s.sqrt(7)*J/2)
assert check(T*T+I+s.Rational(3,2)*T)
assert check(T-I-s.sqrt(7)*J*(T+I))
assert check(J*J+I) and check(K*K-I) and check(J*K+K*J)
a,b,c,d=s.symbols('a b c d'); B=a*I+b*K
assert check(B.T*L*B-(a*a-b*b)*L)
assert check(B*(c*I+d*K)-((a*c+b*d)*I+(a*d+b*c)*K))
assert check((a*I-b*K)*B-(a*a-b*b)*I)
H=s.sqrt(s.Rational(1,8))*I+s.sqrt(s.Rational(7,8))*J
assert check(H*H-T) and check(H.T*H-I)
# Distinct conserved forms; the actual circle step is not a Lorentz boost.
assert (T.T*L*T)[0,0]==s.Rational(1,8) and not check(T.T*L*T-L)
# The central two-step relation is weaker than the prescribed one-step motion.
A=-T.inv(); assert check(A-A.inv()-(T-T.inv())) and not check(A-T)
u,d=s.symbols('u d'); assert s.expand((u-d)**2-(u+d)**2+4*u*d)==0
print('EXACT rotation, midpoint, boost, half-step; two counterchecks; clock defect')
# Independent finite cut model: gradients supported in selected cone, Kirchhoff
# at every non-terminal vertex including its root; Euclidean edge energy.
def edges(root,p,N):
    return [(root+w,j) for n in range(N-len(root)) for w in product(range(p),repeat=n) for j in range(p)]
def projector(root,p,N,ambient):
    es=edges(root,p,N); index={e:i for i,e in enumerate(es)}
    vertices=sorted({v for v,_ in es})
    A=s.zeros(len(vertices),len(es))
    for i,v in enumerate(vertices):
        for j in range(p): A[i,index[(v,j)]]=1
        if v!=root: A[i,index[(v[:-1],v[-1])]]=-1
    null=A.nullspace(); M=s.zeros(len(ambient),len(null)); lookup={e:i for i,e in enumerate(ambient)}
    for j,x in enumerate(null):
        for i,e in enumerate(es): M[lookup[e],j]=x[i]
    return M*(M.T*M).inv()*M.T if null else s.zeros(len(ambient))
for root,p,other,q,N,expected in [((),2,(0,),3,2,True),((),2,(1,),3,3,True),((),3,(0,),2,3,False),((),2,(0,),2,3,False),((),2,(),3,2,False),((0,),2,(1,),3,3,False),((),2,(2,),3,3,False)]:
    ambient=sorted(set(edges(root,p,N)+edges(other,q,N)))
    P=projector(root,p,N,ambient);Q=projector(other,q,N,ambient)
    assert (P*Q!=Q*P)==expected,(root,p,other,q,N)
print('EXACT finite-cut model: 7 crossed/nested/disjoint cases; not infinite theorem')
