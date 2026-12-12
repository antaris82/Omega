from fractions import Fraction as F

# Actual lateral channel coefficient laws from ff_record_tail_contains_age and
# ff_record_tail_before_age_dark; the sums below verify the induced data model.
checks=0
for n in range(128):
    for N in range(128):
        value=sum((F(1,2**(k+1)) for k in range(N+1) if k>n),F(0))
        expected=F(0) if N<=n else F(1,2**(n+1))-F(1,2**(N+1))
        assert value==expected
        assert value<=F(1,2**(n+1))
        checks+=1
print('PASS exact nested-tail weighted prefix energies:',checks)
# A distinct summable weighting w_k=1/((k+1)(k+2)), telescoping.
checks=0
for n in range(64):
    for N in range(n,128):
        assert sum((F(1,(k+1)*(k+2)) for k in range(n+1,N+1)),F(0))==F(1,n+2)-F(1,N+2)
        checks+=1
print('PASS non-dyadic telescoping budget:',checks)
# Rational polynomial projector and its reflection on a crossing plane with
# rational (non-orthonormal) coordinates, plus dark/common fixed directions.
def eye(n): return [[F(i==j) for j in range(n)] for i in range(n)]
def mul(A,B): return [[sum((a*b for a,b in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def sub(A,B): return [[a-b for a,b in zip(r,s)] for r,s in zip(A,B)]
def scale(a,A): return [[a*v for v in row] for row in A]
def transpose(A): return list(map(list,zip(*A)))
I=eye(4); P=[[F(i==j and i!=1) for j in range(4)] for i in range(4)]
checks=0
for p in range(2,10):
  for q in range(p+1,19):
    for k in range(1,7):
      lam=F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
      gram=lam*(1-lam)
      Q=[[lam,gram,F(0),F(0)],[F(1),1-lam,F(0),F(0)],[F(0),F(0),F(0),F(0)],[F(0),F(0),F(0),F(1)]]
      M=mul(mul(P,Q),P)
      D=scale(1/lam,mul(mul(mul(P,sub(M,scale(lam,I))),sub(M,I)),P))
      W=sub(I,scale(2,D)); G=eye(4);G[1][1]=gram
      assert mul(D,D)==D and mul(P,D)==D and mul(Q,D)==scale(0,I)
      assert mul(mul(transpose(W),G),W)==G and mul(W,W)==I and mul(P,W)==mul(W,P)
      assert lam<F(1,3) and lam<F(7,12)**2
      checks+=1
print('PASS algebraic dark reflection in rational crossing coordinates:',checks)
# Non-adaptive observation histories with rank-one crossing factors. Independent
# rational finite matrix comparator; not a new actual Omega geometry check.
from random import Random
rng=Random(181)
def rank(A):
    a=[row[:] for row in A]; m=len(a);n=len(a[0]);r=0
    for j in range(n):
        pivot=next((i for i in range(r,m) if a[i][j]),None)
        if pivot is None: continue
        a[r],a[pivot]=a[pivot],a[r];s=a[r][j];a[r]=[v/s for v in a[r]]
        for i in range(r+1,m):
            s=a[i][j];a[i]=[x-s*y for x,y in zip(a[i],a[r])]
        r+=1
        if r==m: break
    return r
checks=0
for trial in range(96):
    n=8; d=3; U=eye(n); rows=[];cross=0
    for step in range(8):
        # Reflection on a rational vector: crossing iff both block parts nonzero.
        v=[F(rng.randrange(-2,3)) for _ in range(n)]
        if step%3==0: v[d:]=[F(0)]*(n-d)
        if step%5==0: v[:d]=[F(0)]*d
        if not any(v): v[0]=F(1)
        cross+=int(any(v[:d]) and any(v[d:]))
        s=sum(x*x for x in v);R=sub(eye(n),[[2*x*y/s for y in v] for x in v]);U=mul(R,U)
        rows.extend([row[d:] for row in U[:d]])
        assert rank(rows)<=cross
        assert rank([row[d:] for row in U[:d]])<=cross
        checks+=1
print('PASS rank-one crossing budget (synthetic exact comparator):',checks)
# Finite coefficient packets, including exact contribution of all future reads.
checks=0
for trial in range(128):
    n=1+trial%32
    x=[F(rng.randrange(-7,8),rng.randrange(1,8)) for _ in range(n)]
    energy=sum((c*c for c in x),F(0))
    observed=sum((F(1,2**(k+1))*sum((c*c for c in x[:k]),F(0)) for k in range(n+1)),F(0))+F(1,2**(n+1))*energy
    diagonal=sum((c*c*F(1,2**(j+1)) for j,c in enumerate(x)),F(0))
    assert observed==diagonal and observed>=F(1,2**n)*energy
    checks+=1
print('PASS exact weighted channel Gram on finite packets:',checks)
print('LIMIT: no new Lean kernel test; tests validate the rational induced models only.')
