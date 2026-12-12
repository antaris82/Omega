from fractions import Fraction as Q
from itertools import product
import sympy as sp

# Finite comparison of the exact native orbit identities. The truncation is a
# cyclic permutation only beyond the tested horizon; it is not the native limit.
m=12
L,R=0,1
Y=lambda j:2+j
X=lambda j:3+m+j
size=2+2*(m+1)
forward=list(range(size))
chain=[Y(j) for j in range(m,-1,-1)]+[X(j) for j in range(m+1)]
for i,j in zip(chain,chain[1:]+chain[:1]): forward[i]=j
inverse=[forward.index(i) for i in range(size)]
def perm(x,p):
    y=[Q(0)]*size
    for i,j in enumerate(p): y[j]=x[i]
    return y
def swap(x,c):
    y=x.copy(); y[c],y[X(0)]=y[X(0)],y[c]; return y
def step(x,c): return perm(swap(x,c),forward)
def back(x,c): return swap(perm(x,inverse),c)
def energy(x): return sum(t*t for t in x)
checks=0
for aa,bb in product(range(-4,5),repeat=2):
    a,b=Q(aa,5),Q(bb,7); x=[Q(0)]*size; x[L],x[R]=a,b
    for c,d in ((L,R),(R,L)):
        y=x.copy()
        for n in range(1,m+1):
            v=step(y,c); assert back(v,c)==y
            expected=[Q(0)]*size; expected[d]=x[d]; expected[X(n)]=x[c]
            assert v==expected
            assert energy(v)==energy(x)
            assert sum(v[X(j)]**2 for j in range(m+1))==x[c]**2
            y=v; checks+=1
print('PASS',checks,'exact outgoing orbit/energy/inverse comparisons')

# Blank fresh reservoirs, independent orthogonal two-mode rotations.
cs=[(Q(0),Q(1)),(Q(3,5),Q(4,5)),(Q(4,5),Q(3,5)),(Q(5,13),Q(12,13)),(Q(1),Q(0))]
checks=0
for a,b in product([Q(i,5) for i in range(-4,5)],repeat=2):
    if a==b==0: continue
    for (c,s),(d,t) in product(cs,repeat=2):
        l,r=a*a,b*b; L1,R1=(c*a)**2,(d*b)**2
        assert L1+R1+(s*a)**2+(t*b)**2==l+r
        assert L1*r-R1*l==(c*c-d*d)*l*r
        if L1+R1:
            w0=l/(l+r); w1=L1/(L1+R1)
            assert w1-w0==((c*c-d*d)*l*r)/((L1+R1)*(l+r))
        checks+=1
print('PASS',checks,'exact passive attenuation and comparison checks')

# Independent symbolic differentiation of the reduced short-time sign.
a,b,lam,mu=sp.symbols('a b lam mu', real=True)
t=sp.symbols('t',real=True)
L2=a*a*(1-lam*t*t);R2=b*b*(1-mu*t*t)
assert sp.simplify(sp.diff(L2/(L2+R2),t,2).subs(t,0)-2*(mu-lam)*a*a*b*b/(a*a+b*b)**2)==0
print('PASS symbolic blank-exterior second-order contrast identity')
