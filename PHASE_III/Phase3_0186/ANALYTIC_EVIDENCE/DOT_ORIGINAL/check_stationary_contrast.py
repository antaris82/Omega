from fractions import Fraction as Q
from random import Random

c, d, q = Q(-3,4), Q(7,32), Q(7,64)
Y = lambda j: {("in", j): Q(1)}
Z = ("res", 0)

def add(*terms):
    out = {}
    for term in terms:
        for i, t in term.items():
            out[i] = out.get(i, Q(0)) + t
    return {i:x for i,x in out.items() if x}

def scale(x, t):
    return {i:t*v for i,v in x.items()}

def step(x):
    out = []
    for (arm,j), t in x.items():
        if arm == "in":
            out.append({("in",j-1) if j else ("out",0): t})
        elif arm == "res":
            out.append({Z:c*t, ("out",1):d*t})
        elif j:
            out.append({("out",j+1):t})
        else:
            out.append({Z:-2*t, ("out",1):c*t})
    return add(*out)

def pair(x,y):
    return sum((q if i == Z else 1)*v*y.get(i,0) for i,v in x.items())

def projector(vectors):
    return lambda x,y: sum(pair(x,v)*pair(y,v)/pair(v,v) for v in vectors)

orbit = [Y(2)]
for _ in range(31):
    orbit.append(step(orbit[-1]))
assert all(pair(x,y)==(i==j) for i,x in enumerate(orbit) for j,y in enumerate(orbit))

def difference(e,a,b,n):
    x = add(scale(orbit[n+2],a),scale(orbit[n+1],b),scale(orbit[n],-a))
    y = add(scale(orbit[n+2],a),scale(orbit[n+1],-b),scale(orbit[n],-a))
    return e(x,x)-e(y,y)

rng = Random(489)
allcoords = list({i:0 for row in orbit for i in row})
allcoords.sort()
count = 0
for rep in range(10):
    e = projector([{i:Q(rng.randrange(-4,5)) for i in allcoords}])
    for start in range(6):
        for length in range(1,21):
            a,b = Q(rep+1, 2), Q((-1)**rep * (rep+2), 3)
            total = sum(difference(e,a,b,n) for n in range(start,start+length))
            idx = start + length
            assert total == 4*a*b*(e(orbit[idx], orbit[idx+1])-e(orbit[start],orbit[start+1]))
            assert abs(total) <= 4*abs(a*b)
            count += 1
for start in range(4):
    for length in range(2,20):
        end = start+length
        e = projector([add(orbit[start],scale(orbit[start+1],-1)),add(orbit[end],orbit[end+1])])
        assert sum(difference(e,Q(1),Q(1),n) for n in range(start,end)) == 4
        count += 1
print(f"{count} exact cases verified; the finite-horizon constant 4 is sharp.")
