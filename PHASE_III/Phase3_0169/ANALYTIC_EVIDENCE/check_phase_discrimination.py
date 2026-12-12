from fractions import Fraction as Q

inside=Q(1,4)
outside=Q(3,4)
assert inside+outside==1 and inside-outside==-Q(1,2)
assert 1-(inside-outside)**2==outside
error=Q(1,16)
assert (1-2*error)**2==Q(49,64)>outside
for a in range(-9,10):
    for b in range(-9,10):
        u=(Q(a,5),Q(b,7))
        v=(Q(b,3),Q(a,4))
        dot=lambda x,y:sum(s*t for s,t in zip(x,y))
        plus=tuple(s+t for s,t in zip(u,v))
        minus=tuple(s-t for s,t in zip(u,v))
        assert dot(plus,minus)==dot(u,u)-dot(v,v)
print("PASS: fixed preparation norms and overlap, and exact 1/16 error obstruction.")
