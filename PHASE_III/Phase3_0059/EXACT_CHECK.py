from fractions import Fraction as F
from random import Random
if not __debug__: raise RuntimeError('assertions required')
rng=Random(5901); count=0
def check(x):
 global count
 assert x
 count+=1
def add(a,b):return tuple(x+y for x,y in zip(a,b))
def mul(s,a):return tuple(s*x for x in a)
def dot(a,b):return sum(x*y for x,y in zip(a,b))
def J(a):return tuple(x for u,v in zip(a[::2],a[1::2]) for x in (-v,u))
def T(a):return (F(0),F(0))+a[:-2]
def S(a):return a[2:]+(F(0),F(0))
def D(a):return a[:2]+(F(0),)*(len(a)-2)
for n in range(2,22):
 for _ in range(20):
  # reserve final block for the shifted image; no finite truncation called globally isometric
  a=tuple(F(rng.randrange(-20,21),rng.randrange(1,13)) for i in range(2*n-2))+(F(0),F(0));b=tuple(F(rng.randrange(-20,21),rng.randrange(1,13)) for i in range(2*n))
  check(S(T(a))==a);check(T(S(b))==add(b,mul(-1,D(b))));check(T(J(a))==J(T(a)));check(S(J(b))==J(S(b)));check(D(J(b))==J(D(b)));check(dot(T(a),b)==dot(a,S(b)));check(dot(T(a),T(a))==dot(a,a));check(dot(D(b),T(a))==0);check(dot(b,b)==dot(D(b),D(b))+dot(S(b),S(b)));check(D(D(b))==D(b));check((S(b)==(0,)*len(b))==(D(b)==b))
  c=b[:2]+(F(0),)*(len(b)-2);check(S(c)==(0,)*len(c));check(D(c)==c);check(T(S(T(a)))==T(a));check(T(S(b))==b if b[:2]==(0,0) else T(S(b))!=b)
  # ambient complement coordinate stays fixed, global J kills it
  v=F(rng.randrange(-9,10),3);w=F(rng.randrange(-9,10),5)
  check(dot(T(a),b)+v*w==dot(a,S(b))+v*w);check(add(D(b),T(S(b)))==b)
for k in range(100):
 e=F(1,2**k); j=k+1;l=k+2
 check(F(1,2**(2*j+1))<=F(1,2**l));check(2*F(1,2**l)+2*F(1,2**(2*j+1))<=e)
print('PASS',count,'exact rational finite-support and dyadic-bound assertions; not Lean or actual Omega verification')
