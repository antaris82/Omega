from fractions import Fraction as Q
from collections import Counter
from itertools import product
counts=Counter()
def check(name, cond):
    assert cond, name
    counts[name]+=1
def add(x,y):
    z=dict(x)
    for k,v in y.items(): z[k]=z.get(k,0)+v
    return {k:v for k,v in z.items() if v}
def scale(a,x): return {k:a*v for k,v in x.items() if a*v}
def dot(x,y): return sum(v*y.get(k,0)*({'eta':Q(5,4),'h':Q(15,64)}.get(k,1)) for k,v in x.items())
e={'eta':Q(1)}; h={'h':Q(1)}; inlet=dict(zip(range(-4,0),map(lambda a:Q(a,8),(3,2,1,1))))
v=add(h,scale(-1,inlet)); c=Q(-1,2)
def U(x):
    a=x.get('eta',0); b=x.get('h',0); z={k:w for k,w in x.items() if k not in ('eta','h')}; return add(z,{'eta':c*a+Q(3,8)*b,'h':-2*a+c*b})
def R(x): return add(x,scale(-Q(64,15)*dot(v,x),v))
def shift(x,n): return {k+n if isinstance(k,int) else k:w for k,w in x.items()}
def T(x):return shift(R(U(x)),4)
def region(x):return {k:w for k,w in x.items() if k in ('eta','spectator')}
def exterior(x):return {k:w for k,w in x.items() if k not in ('eta','spectator')}
check('packet norm',dot(inlet,inlet)==dot(h,h)==Q(15,64))
for j,k in product(range(20),repeat=2):check('block Gram',dot(shift(inlet,4*(j+1)),shift(inlet,4*(k+1)))==(Q(15,64) if j==k else 0))
basis=[e,h,{'spectator':Q(1)}]+[{k:Q(1)} for k in range(-12,13)]
for x,y in product(basis,repeat=2):check('step pairing',dot(T(x),T(y))==dot(x,y))
for a,b in product([Q(-2),Q(-1,3),Q(0),Q(2,5),Q(1)],repeat=2):
    x=add(scale(a,e),{'spectator':b});z=x;out={}
    for n in range(21):
        check('exact regional energy',dot(region(z),region(z))==a*a*Q(5,4)*Q(1,4)**n+b*b)
        check('all-age rank one',exterior(z)==out)
        check('energy conservation',dot(z,z)==dot(x,x))
        # The newest emission has coefficient -2 a c^n; the old blocks shift.
        out=add(shift(exterior(z),4),scale(-2*a*c**n,shift(inlet,4)))
        z=T(z)
# Independent two-track decoder; four orthonormal coordinates.
v={0:1,1:-1,2:-1,3:-1}; plus={0:1,1:1};minus={0:1,1:-1};other={2:1,3:1}
def decoder(x):return add(x,scale(-Q(1,2)*dot(v,x),v))
check('phase decoder',decoder(plus)==plus);check('phase decoder',decoder(minus)==other)
for i,j in product(range(4),repeat=2):check('decoder pairing',dot(decoder({i:1}),decoder({j:1}))==int(i==j))
for a,b in product(range(-4,5),repeat=2):
    z=decoder(add(scale(a,plus),scale(b,minus)))
    check('superposition preserved',z==add(scale(a,plus),scale(b,other)))
    check('record energies',sum(z.get(i,0)**2 for i in [0,1])==2*a*a and sum(z.get(i,0)**2 for i in [2,3])==2*b*b)
# Rank one instantaneous observation can have rank two history in a different model.
def observation(x): return x[0]
def exchange(x): return (x[1],x[0])
history=lambda x:(observation(x),observation(exchange(x)))
u,w=history((1,0)),history((0,1))
check('rank-one history counterexample',u[0]*w[1]-u[1]*w[0]==1)
for k,n in counts.items():print(f'{k}: {n} PASS')
print('TOTAL',sum(counts.values()),'PASS; exact rational coordinate model, not an Omega instantiation or Lean kernel check')
