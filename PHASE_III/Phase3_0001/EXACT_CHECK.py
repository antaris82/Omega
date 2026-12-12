from fractions import Fraction as F
import itertools as it
import sympy as s
Q=s.Rational
count={}
def check(k,x):
    assert x,k
    count[k]=count.get(k,0)+1
I=s.eye(2); R=s.diag(1,0)
for t in map(Q,range(-8,9)):
    c=(1-t*t)/(1+t*t); b=2*t/(1+t*t)
    T=s.Matrix([[c,-b],[b,c]]); S=T.T; D=2*I-T-S
    check('difference_factor',D==(T-I).T*(T-I))
    for x,y in it.product([s.Matrix([1,0]),s.Matrix([2,-3]),s.Matrix([0,0])],repeat=2):
        norm=lambda x:(x.T*x)[0]
        H=lambda x,y:norm(y-x)+(x.T*D*y)[0]
        z=(T+S)*y-x
        check('wave_energy',2*H(x,y)==norm(y-T*x)+norm(y-S*x))
        check('wave_defects',z-T*y==S*(y-T*x) and z-S*y==T*(y-S*x))
        check('conservation',H(y,z)==H(x,y))
        u=R*x
        check('observation_defect',norm(u)-norm(R*T*u)==norm((I-R)*T*u))
    for m,n in it.product(range(4),repeat=2):
        check('memory',R*T**(m+n)*R-R*T**m*R*T**n*R==R*T**m*(I-R)*T**n*R)
for p,k,m in it.product(range(2,7),range(1,5),range(1,7)):
    A=(1-F(1,p**(2*k)))/ (p+1)
    q=list(range(p+1,p+m+1)); l=[A*(1-F(p-1,j-1)) for j in q]
    ds=[b-a for a,b in zip([F(0)]+l,l+[F(1)])]
    check('increments_positive',all(x>0 for x in ds))
    G=s.Matrix([[min(a,b)-a*b for b in l] for a in l])
    check('gram_determinant',G.det()==s.prod(ds))
    check('cauchy_bound',all(0<l[j]-l[i]<=A*F(p-1,q[i]-1) for i in range(m) for j in range(i+1,m)))
for m in range(2,7):
    u=s.eye(m+1)[:,0]
    w=[s.eye(m+1)[:,i]+i*s.eye(m+1)[:,1] for i in range(1,m+1)]
    a=lambda v:v*u.T-u*v.T
    for v,z in it.combinations(w,2):
        check('lie_bracket',a(v)*a(z)-a(z)*a(v)==z*v.T-v*z.T)
    mats=[a(v) for v in w]+[a(v)*a(z)-a(z)*a(v) for v,z in it.combinations(w,2)]
    check('skew_span',s.Matrix.hstack(*[x.reshape((m+1)**2,1) for x in mats]).rank()==m*(m+1)//2)
keep=1+2*F(1,4)-2*F(4,9)
check('root_scalar',keep==F(11,18) and 1-keep**2==F(203,324) and -2*F(-2,9)==F(4,9))
for k,v in sorted(count.items()): print(k,v)
print('PASS exact algebraic model assertions:',sum(count.values()))
print('Scope: rational finite models and scalar identities only; no Lean or infinite Omega validation.')
