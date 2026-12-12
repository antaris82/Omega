from fractions import Fraction as Q
from itertools import product
import random
checks=0
def check(p):
    global checks
    assert p
    checks+=1
# Weighted frame: use rational coordinates in a rescaled frame, not
# approximate square roots of the actual unit-frame coefficients.
for p in (1,2,3,7,17):
  for C in (Q(1),Q(3,7),Q(13,2)):
    n=4
    d=[C/Q((p+i)*(p+i+1)) for i in range(2*n)]
    w=[d[2*i]+d[2*i+1] for i in range(n)]
    tail=lambda r:C/Q(p+2*r)
    bits=list(product((False,True),repeat=n))
    # On a signed J orbit, the even and odd directions are orthogonal.
    # Represent output as signed coefficients in the frame with swapped weights.
    def vector(s):return tuple(z for b in s for z in (-1 if b else 1,1 if b else -1))
    metric=tuple(z for i in range(n) for z in (d[2*i+1],d[2*i]))
    def dot(a,b):return sum(x*y*z for x,y,z in zip(a,b,metric))
    def dist(a,b):return dot(tuple(x-y for x,y in zip(a,b)),tuple(x-y for x,y in zip(a,b)))
    def hd(s,t):return 4*sum(wi for wi,a,b in zip(w,s,t) if a!=b)
    for r in range(n+1):
      check(sum(w[r:])==tail(r)-tail(n))
    for s in bits:
      a=vector(s);check(dot(a,a)==tail(0)-tail(n))
      check(tuple(-x for x in a)==vector(tuple(not x for x in s)))
      for i in range(n):
        # The normalized odd coefficient read (c_odd(B)c_even(A))/d_even.
        check(Q(a[2*i+1])*d[2*i]/d[2*i]==(1 if s[i] else -1))
      for r in range(n+1):
        t=tuple(s[i] if i<r else not s[i] for i in range(n))
        check(dist(a,vector(t))==4*(tail(r)-tail(n)))
        check(t[:r]==s[:r])
      for t in bits:
        b=vector(t);check(dist(a,b)==hd(s,t));check((dist(a,b)==0)==(s==t))
        check(dist(a,b)==dist(b,a));check(dist(a,b)>=0)
        for r in range(n+1):
          if s[:r]==t[:r]:check(dist(a,b)<=4*(tail(r)-tail(n)))
        for u in bits:
          c=vector(u);check(hd(s,u)<=hd(s,t)+hd(t,u))
          for i in range(n):check((s[i]==u[i]) or s[i]!=t[i] or t[i]!=u[i])
        for i in range(n):
          if s[i]!=t[i]:check(hd(s,t)>=4*w[i])
    a=(False,)*n;b=(True,False,False,False);c=(True,True,False,False);e=(False,True,False,False)
    check(hd(a,c)>max(hd(a,b),hd(b,c)))
    check(hd(a,c)==hd(a,b)+hd(b,c))
    check(tuple(x+y for x,y in zip(vector(a),vector(c)))==tuple(x+y for x,y in zip(vector(b),vector(e))))
    # General squared Euclidean distance does not satisfy triangle.
    check(Q(2)**2>Q(1)**2+Q(1)**2)
    # Algebraic tail, not geometric; increasing prefixes uniformly approximate it.
    for r in (0,1,7,100):
      check(tail(r)-tail(r+1)==C/Q((p+2*r)*(p+2*r+1))+C/Q((p+2*r+1)*(p+2*r+2)))
print(f'PASS {checks} exact rational finite-model assertions')
