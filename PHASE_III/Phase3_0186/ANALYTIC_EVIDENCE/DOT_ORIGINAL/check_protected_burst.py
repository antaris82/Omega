from fractions import Fraction as Q

def run(a, b, steps=60, inlet=None):
    c,d = Q(-3,4),Q(7,32)
    mouth,t = a,Q(0)
    inlet = [b,-a*c*c,-b*c*c,0] if inlet is None else list(inlet)
    bank,store = [],{}
    energies=[]
    for _ in range(steps):
        if bank:
            assert len(bank)==2
            e1,e0=bank
            assert 0 not in store
            store[0] = ((e1+e0)/2,(e1-e0)/2)
        bank = []
        store = {j+2:packet for j,packet in store.items()}
        for _ in range(2):
            bank.insert(0,c*mouth+d*t)
            t = -2*mouth+c*t
            mouth = inlet.pop(0) if inlet else 0
        energies.append(tuple(2*sum(pair[i]**2 for pair in store.values()) for i in (0,1)))
    return energies, store, (mouth,t,bank)

left, ls, lc = run(Q(1),Q(1))
right, rs, rc = run(Q(1),Q(-1))
assert all(e==(Q(625,256),Q(49,256)) for e in left[2:])
assert all(e==(Q(49,256),Q(625,256)) for e in right[2:])
assert lc==rc==(0,0,[0,0])
assert sum(left[-1])==2+2*Q(81,256)
for i in range(-5,6):
    for j in range(-5,6):
        a,b = Q(i,3),Q(j,5)
        l,_,_ = run(a,b,6)
        r,_,_ = run(a,-b,6)
        assert all(x[0]-y[0]==Q(9,4)*a*b for x,y in zip(l[2:],r[2:]))
        assert all(x[1]-y[1]==-Q(9,4)*a*b for x,y in zip(l[2:],r[2:]))
print("Verified exact two-register energies at 116 later rounds and 121 signed source pairs.")

a = Q(9,16)
left_inputs = [Q(15,64),Q(-57,64),Q(-9,16),Q(0)]
right_inputs = [Q(-57,64),Q(-15,64),Q(9,16),Q(0)]
l,_,lc = run(a,0,inlet=left_inputs)
r,_,rc = run(a,0,inlet=right_inputs)
assert all(e==(Q(3033,2048),0) for e in l[2:])
assert all(e==(0,Q(3033,2048)) for e in r[2:])
assert a*a + sum(x*y for x,y in zip(left_inputs,right_inputs)) == 0
assert a*a + sum(x*x for x in left_inputs) == a*a + sum(x*x for x in right_inputs) == Q(3033,2048)
assert lc==rc==(0,0,[0,0])
print("Verified exact exclusive register readouts in 116 additional post-write cases.")
