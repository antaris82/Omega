from fractions import Fraction as F

c,d=F(4,5),F(3,5)
sigma2=1+c*c
checks=0
def check(a,b):
    global checks
    assert a==b,(a,b)
    checks+=1

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)),F(0))

def step(h,ins,outs):
    return c*h-d*ins[0], ins[1:]+[F(0)], [d*h+c*ins[0]]+outs[:-1]

def iterstep(h,ins,outs,n):
    for _ in range(n): h,ins,outs=step(h,ins,outs)
    return h,ins,outs

N=40
zero=[F(0)]*N
check(c*c+d*d,1)
check(F(1,5)*F(4,5)*4,c*c)
check(d*d/(1-c**4),F(25,41))
check(d*d*c*c/(1-c**4),F(16,41))
# Block colligation and orthogonal labels without irrational normalization.
for m in range(1,13):
    H=[c**(m-1-j) for j in range(m)] # chronological r1...rm orientation below
    held,_,out=iterstep(F(1),zero[:],zero[:],m)
    check(held,c**m)
    check(out[:m],[d*c**(m-1-j) for j in range(m)])
    check(dot(out,out),1-c**(2*m))
    # Each incoming column; its guard row and the output overlap are exact.
    cols=[]
    for k in range(m):
        ins=zero[:]; ins[k]=1
        a,_,v=iterstep(F(0),ins,zero[:],m)
        check(a,-d*c**(m-1-k))
        check(dot(out,v),-held*a)
        cols.append([a]+v[:m])
    for i in range(m):
        for j in range(m): check(dot(cols[i],cols[j]),int(i==j))
# Two-block bypass and its midpoint; finite input collision.
b=[F(1),-c]+zero[2:]
a,_,v=iterstep(F(0),b[:],zero[:],1)
check(a*a/sigma2,F(9,41))
a,_,v=iterstep(F(0),b[:],zero[:],2)
check(a,F(0));check(v[:2],[-1,c]);check(dot(v,v),sigma2)
check(dot([c,1],v[:2]),0)
f=[F(3,4),F(1,2),F(1,4),F(1,4),F(1,4)]+zero[5:]
check(dot(f,f),1);check(step(F(0),f,zero[:])[2][0],d)
# A phase-blind readout must suppress all shifts of the bypass vector.
# Finite inverse telescoping: e_j = -sum c^k J_(j+k) + c^M e_(j+M), unnormalized J.
for m in range(1,30):
    for k in range(m+1):
        lhs=( -sum((c**j*((-1 if k==j else 0)+(c if k==j+1 else 0)) for j in range(m)),F(0)) + (c**m if k==m else 0))
        check(lhs,int(k==0))
check(2*sigma2/(1-c)**2,82)
# Sharpness: finite constant packets, checked as rational squared overlaps.
for n in range(1,65):
    odd=n*(1-c)**2/(2*n*sigma2)
    even=((n-1)*(1-c)**2+1)/(2*n*sigma2)
    check(odd,F(1,82))
    check(even-odd,(1-(1-c)**2)/(2*n*sigma2))

# Entry vector g1=d h+c i0, E g1=0, L g1=r1.
a,_,v=step(d,[c]+zero[1:],zero[:]);check(a,0);check(v[0],1)
# Previous one-sided leakage bound does not imply global projection distance.
# A direct summand of a bilateral shift with a half-line projection has zero
# forward leakage but a unit difference on its first incoming vector.
# Purely finite two-projector component checks use rational squared entries.
delta=F(1,18)
check((1-delta)*delta, F(17,324))
check(delta*delta+delta*(1-delta),delta)
print(f'PASS: {checks} exact rational checks (conditional scattering model; not kernel evidence)')
