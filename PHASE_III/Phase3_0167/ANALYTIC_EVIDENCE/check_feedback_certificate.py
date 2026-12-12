from fractions import Fraction as Q

def lam(p):
    return Q(p-1,p**3)

def arm(p,q):
    return 1+Q(1,max(p,q)-1)

def pair(p,c,q,d):
    return arm(p,q)*sum((Q(i==c)-Q(1,p))*(Q(i==d)-Q(1,q)) for i in range(min(p,q)))

a=513
assert pair(2,0,a,0)==Q(a,2*(a-1))>=Q(1,2)
assert pair(a,0,a,a-2)==pair(a,a-2,a,a-1)==-Q(1,a-1)
assert all(pair(p,c,p,c)==1 for p,c in ((2,0),(a,0),(a,a-2),(a,a-1)))
sep=Q(7,64)-Q(27,a-1)
assert sep==Q(29,512)>0
assert 4+2*(a-1)+Q(a)/(1-pair(a,a-2,a,a-1))==3*a+1
beta=sep*min(lam(a),lam(2))/(4*(3*a+1))
assert beta==Q(29,6160*a**3)>0
cuts={(p,None) for p in (2,a)}
for p,c in ((2,0),(a,0),(a,a-2),(a,a-1)):
    cuts.add((p,c))
    cuts.add((p+1,c))
assert len(cuts)==10
print(f"PASS: four unit probes, mixed and simplex pairings, ten sectors, exact beta = {beta}.")
