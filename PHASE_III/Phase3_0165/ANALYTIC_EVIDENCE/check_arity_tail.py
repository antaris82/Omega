from fractions import Fraction as Q
from itertools import product

def gamma(q):
    return Q(1, (q-2)*(q-1))

def angle(p, q):
    return Q((p-1)*(q-p), p*p*(q-1))

def radial(a,b,path):
    return Q(1, a**len(path)*(max(a,b)-1)) if all(c<a for c in path) else Q(0)

cases=0
for q in range(3,19):
    for d in range(5):
        for path in product((0,q-2,q-1,q), repeat=d):
            lhs=radial(q-1,q-1,path)-radial(q-1,q,path)-radial(q,q-1,path)+radial(q,q,path)
            assert lhs==(gamma(q)*Q(1,(q-1)**d) if all(c<q-1 for c in path) else 0)
            cases+=1
    for p in range(2,q):
        assert angle(p,q)-angle(p,q-1)==Q((p-1)**2,p*p)*gamma(q)
print(f"PASS: {cases} exact radial Gram instances and all one-edge increments in the sampled arity window.")

for n in range(2,257):
    tail=Q(1,n-1)
    w=sum((Q(1,p*(n-1)) for p in range(3,n+1)),Q(0))+Q(1,max(2,n))
    harmon=sum((Q(1,k) for k in range(1,n+1)),Q(0))
    assert 25924*w+740*tail <= 27000*(harmon+1)/(n-1)
    for stop in (n+1,n+5,n+50):
        assert sum((gamma(q) for q in range(n+1,stop+1)),Q(0))+Q(1,stop-1)==tail
        assert all(gamma(q)/4*(1-gamma(q)/4)>=Q(7,32)*gamma(q) for q in range(n+1,stop+1))
print("PASS: arity-tail arithmetic, telescoping and lower test for cutoffs 2 through 256.")
