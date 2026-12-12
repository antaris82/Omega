from fractions import Fraction as Q
from itertools import product
count=0
def check(x):
 global count
 assert x
 count+=1
for p in range(2,9):
 C=Q(5*(p-1),p)
 def v(q,k,scan):return Q(5,p)*(1-Q(1,p)**scan)+C/(q-1)*Q(1,q)**k
 def edge(q,c):return v(q,0,0)-v(q,1,0) if c<q else Q(0)
 for n,j in product(range(16),repeat=2):
  q=p+j; z=edge(q,p+n)-edge(q,p+n+1)
  check(z==(C/q if j==n+1 else 0))
  znext=edge(q+1,p+n)-edge(q+1,p+n+1)
  check(znext-z==(C/(p+n+1) if j==n else -C/(p+n+1) if j==n+1 else 0))
 for q,k in product(range(p,p+12),range(1,20)):
  check(v(q,k-1,k-1)-v(q,k,k)==C*(Q(1,q)**k-Q(1,p)**k))
 # finite Vandermonde elimination: explicit polynomial annihilates all other bases.
 for m,K in product(range(1,9),range(0,8)):
  bases=[Q(1,p+i) for i in range(m)]
  coeff=[Q((-1)**i*(i+1),i+2) for i in range(m)]
  moments=[sum(a*r**(K+j) for a,r in zip(coeff,bases)) for j in range(m)]
  for i,r in enumerate(bases):
   poly=[Q(1)]
   for j,s in enumerate(bases):
    if i==j:continue
    a=[Q(0)]*(len(poly)+1)
    for t,c in enumerate(poly):a[t]-=s*c;a[t+1]+=c
    poly=a
   lhs=sum(a*b for a,b in zip(poly,moments));den=r**K
   for s in bases:
    if s!=r:den*=r-s
   check(den!=0 and lhs/den==coeff[i])
 # exact unnormalized finite tail reduction, D_j=Y_{j+1}-Y_j.
 for N in range(8):
  z=Q(3,5);co=[Q(i+1,i+2) if i<N else z for i in range(12)]
  for k in range(1,10):
   y=lambda j:C*(Q(1,p+j)**k-Q(1,p)**k)
   full=sum(co[j]*(y(j+1)-y(j)) for j in range(12))
   tail=sum(co[j]*(y(j+1)-y(j)) for j in range(N))+z*(y(12)-y(N))
   check(full==tail)
print(count,'PASS (exact rational finite models; not a kernel proof)')
