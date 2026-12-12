from fractions import Fraction as Q
count=0
def check(a,b):
 global count
 assert a==b,(a,b)
 count+=1
# Exact optimal chain fit via weighted sums of the independently constructed telescopes.
for q in range(1,13):
 for N in range(1,41):
  S=sum(q**(2*k) for k in range(N+1))
  residual=[Q(q**k,S) for k in range(N+1)]
  e=[Q(1)]+[Q(0)]*N
  projection=[Q(0)]*(N+1)
  for n in range(1,N+1):
   weight=Q(q**(2*n),S)
   projection[0]+=weight
   projection[n]-=weight*Q(1,q**n)
  check([a-b for a,b in zip(e,projection)],residual)
  check(sum(x*x for x in residual),Q(1,S))
  check(all(q*residual[k]==residual[k+1] for k in range(N)),True)
  check(sum(a*b for a,b in zip(projection,residual)),0)
  check(Q(1,S)<Q(1,q**(2*N)),True)
  check(Q(1,S),Q(1,N+1) if q==1 else Q(q*q-1,q**(2*N+2)-1))
  if q==1:
   # Lean candidate averages stages 1,...,N, not 0,...,N.
   avg=[Q(0)]*(N+1)
   for n in range(1,N+1):
    avg[0]+=Q(1,N); avg[n]-=Q(1,N)
   check(sum((a-b)**2 for a,b in zip(e,avg)),Q(1,N))
# G432 selected-sector model. Incoming edge -r, selected outgoing shells
# of multiplicity q^(n+1), truncated potential r^(n+1) at depth <= H.
for q in range(2,13):
 r=Q(1,q); c=1-r
 for H in range(35):
  stage_err=c*c+sum(q**(n+1)*(c*r**(n+1))**2 for n in range(H))+q**(H+1)*r**(2*H+2)
  check(stage_err,c+r**(H+2))
  # The first truncated shell discrepancy plus the analytic geometric tail.
  first=q**(H+1)*(r**(H+2))**2
  rest=c*r**(H+2)
  check(first+rest,r**(H+2))
  check((-c),q*(-c*r))
  check(r*r+c*r,r)
  check(c*c+c*r,c)
print(f'PASS {count} exact rational model assertions; no kernel or full Omega projection claim')
