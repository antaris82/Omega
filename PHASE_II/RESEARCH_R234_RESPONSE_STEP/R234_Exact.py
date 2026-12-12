from pathlib import Path
import re
import sympy as s
D=Path(__file__).resolve().parent
source=(D/'R234_ResponseStepCore.lean').read_text()
rows=re.findall(r'^private theorem r234_alg_(\w+) \((.*?) : TreeR QStar\) : (.*?) = (.*?) :=$',source,re.M)
assert len(rows)==12
for n,vs,l,r in rows:
    syms={v:s.Symbol(v) for v in vs.split()}
    conv=lambda a:s.sympify(a.replace('𝟙','1').replace('𝟘','0'),locals=syms)
    assert s.expand(conv(l)-conv(r))==0,n
print('12 exact scalar identities from Lean theorem statements: PASS')
I=s.eye(6);lam=s.Rational(1,8);d=s.sqrt(lam*(1-lam));h=s.Matrix(range(1,7));B=I-2*h*h.T/(h.T*h)[0]
w,v=B[:,0],B[:,1];S=w*w.T+v*v.T;J=v*w.T-w*v.T
P=B*s.diag(1,0,0,0,1,1)*B.T
q=s.sqrt(lam)*w-s.sqrt(1-lam)*v
Q=q*q.T+B[:,3]*B[:,3].T+B[:,5]*B[:,5].T
simp=lambda M:M.applyfunc(s.simplify)
Z=s.zeros(6)
for A in (P,Q):assert simp(A*A-A)==Z and A.T==A
assert simp((P*Q-Q*P)/d-J)==Z
T=simp((2*P-I)*(2*Q-I));a=2*lam-1;b=2*d
assert simp(T.T*T-I)==Z
assert simp(T*S-a*S-b*J)==Z
assert simp((T*T-I)*(T*T-2*a*T+I))==Z
E=[simp((I+T)*(I-S)/2),simp((I-T)*(I-S)/2),simp((S-s.I*J)/2),simp((S+s.I*J)/2)]
values=[1,-1,a+s.I*b,a-s.I*b]
assert simp(sum(E,Z)-I)==Z
for i,A in enumerate(E):
    assert simp(A*A-A)==Z and simp(A.conjugate().T-A)==Z and A!=Z
    assert simp(T*A-values[i]*A)==Z
    for j,C in enumerate(E):
        if i!=j:assert simp(A*C)==Z
assert simp(T-sum((z*A for z,A in zip(values,E)),Z))==Z
assert simp(((I+T)/2)**2-(I+T)/2)!=Z
assert simp(T.T*E[2]-values[2]*E[2])!=Z
# integer recurrence used in the nonperiodicity argument; finite check only.
u,v0=2,-3
for n in range(1,101):
    assert v0%2==1
    u,v0=v0,-3*v0-4*u
print('EXACT PASS: reflection product, four eigenvalues, orthogonal resolution, two negative controls; recurrence sample n=1..100')
