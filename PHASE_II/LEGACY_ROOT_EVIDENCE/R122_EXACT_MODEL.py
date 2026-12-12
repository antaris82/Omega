from fractions import Fraction as Q
from itertools import product
from random import Random
rng=Random(122)
counts={}
def check(test,label):
    assert test,label
    counts[label]=counts.get(label,0)+1
def words(q,n): return product(range(q),repeat=n)
def sq(x): return x*x
# Algebra, arbitrary signed values and nonnegative weights including zero.
for _ in range(1300):
    p,x,y=[Q(rng.randrange(-9,10),rng.randrange(1,10)) for _ in range(3)]
    check(p*sq(x+y)+sq(x-p*y)==(1+p)*(sq(x)+p*sq(y)),'scaled_square')
    w=[Q(rng.randrange(0,9),rng.randrange(1,9)) for _ in range(rng.randrange(0,12))]
    f=[Q(rng.randrange(-20,21),rng.randrange(1,9)) for _ in w]
    W=sum(w); S=sum(a*b for a,b in zip(w,f)); T=sum(a*b*b for a,b in zip(w,f))
    check(S*S<=W*T,'weighted_CS')
    d=[Q(rng.randrange(-20,21),rng.randrange(1,9)) for _ in w]
    w=[a+1 for a in w]
    check(sq(sum(d))<=sum(w)*sum(b*b/a for a,b in zip(w,d)),'increment_CS')
# Use reversed addresses: child = (c,) + parent. Primitive energy, not complete-graph response.
for q in range(1,6):
    for h in range(1,5):
        for _ in range(12):
            b=Q(rng.randrange(-4,5),3)
            U={w:Q(rng.randrange(-12,13),7) for j in range(h) for w in words(q,j)}
            U.update({w:b for w in words(q,h)})
            E=lambda j:sum(sq(U[w[1:]]-U[w]) for w in words(q,j+1))
            level=lambda j:(q-1)*sum(sq(U[w]-b) for w in words(q,j))
            for j in range(h): check(level(j)<=E(j)+level(j+1),'q_level')
            check((q-1)*sq(U[()]-b)<=sum(E(j) for j in range(h)),'q_cut')
        # Radial sharp comparison, independent of the lower bound proof.
        g=Q(1,h) if q==1 else Q(q-1)/(1-Q(q)**(-h))
        a=Q(1)/(1+g)
        u=[a*(1-Q(j,h)) if q==1 else a*(Q(q)**(-j)-Q(q)**(-h))/(1-Q(q)**(-h)) for j in range(h+1)]
        exact=sq(1-a)+sum(q**(j+1)*sq(u[j]-u[j+1]) for j in range(h))
        check(exact==g/(1+g),'radial_optimum')
for _ in range(45):
    H=6; U={w:Q(rng.randrange(-20,21),rng.randrange(1,12)) for j in range(H+1) for w in words(2,j)}
    for n in range(H+1):
        for k in range(H-n+1):
            m=n+k
            E=sum(sq(U[w[1:]]-U[w]) for j in range(n,m) for w in words(2,j+1))
            acc=Q(0); D=Q(0)
            window={(w[1:],w[0]) for j in range(n,m) for w in words(2,j+1)}
            check(len(window)==sum(2**(j+1) for j in range(n,m)),'window_nodup')
            for w in words(2,m):
                ds=[U[w[i+1:]]-U[w[i:]] for i in range(k)]
                weights=[Q(1,2**(m-i)) for i in range(k)]
                assert sum(weights)+Q(1,2**m)==Q(1,2**n)
                T=sum(d*d/a for d,a in zip(ds,weights)); diff=U[w[k:]]-U[w]
                assert sum(ds)==diff
                assert diff*diff<=Q(1,2**n)*T
                acc+=T; D+=diff*diff
            check(Q(1,2**m)*acc==E,'window_cost_average')
            check(Q(1,2**m)*D<=Q(1,2**n)*E,'binary_L2_window')
# A clipped remainder is nonexpansive. Used only in next-step density analysis.
for _ in range(500):
    t=Q(rng.randrange(1,8),9); a,b=[Q(rng.randrange(-20,21),7) for _ in range(2)]
    clip=lambda z:max(-t,min(t,z))
    check(abs(clip(a)-clip(b))<=abs(a-b),'clipping_nonexpansive')
print('R122 exact rational model:',sum(counts.values()),'checks',counts)
