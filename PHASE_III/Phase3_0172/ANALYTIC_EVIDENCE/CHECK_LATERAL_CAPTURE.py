from fractions import Fraction as F
from random import Random
rng=Random(1702)
def energy(x): return sum((v*v for v in x.values()),F(0))
def out(x): return {k:v for k,v in x.items() if isinstance(k,int) and k>=0 or k=="output spectator"}
def inp(x): return {k:v for k,v in x.items() if isinstance(k,int) and k<0 or k=="input spectator"}
def step(x): return {(k+1 if isinstance(k,int) else k):v for k,v in x.items()}
# Coordinate n=-1 is inlet i_0, n=0 is outlet o_0.
for _ in range(120):
    x={k:F(rng.randrange(-7,8),rng.randrange(1,8)) for k in range(-16,17)}
    x.update({"input spectator":F(1,3),"output spectator":F(2,7),"external spectator":F(3,8)})
    y=x
    for t in range(25):
        arrived=sum((x.get(-j-1,F(0))**2 for j in range(t)),F(0))
        assert energy(out(y))==energy(out(x))+arrived
        assert energy(inp(y))==energy(inp(x))-arrived
        assert energy(y)==energy(x)
        assert energy(out(step(y)))-energy(out(y))==x.get(-t-1,F(0))**2
        y=step(y)
print("PASS 3000 exact rational capture/energy/arrival identities (finite support comparison)")
for n in range(12):
    for m in range(1,81):
        v={n+1+j:F((-1)**j) for j in range(m)}
        sv=step(v); diff={k:sv.get(k,0)-v.get(k,0) for k in sv.keys()|v.keys()}
        assert energy(v)==m and energy(diff)==4*m-2
print("PASS 960 alternating-packet squared norm identities; analytic supremum 2")
