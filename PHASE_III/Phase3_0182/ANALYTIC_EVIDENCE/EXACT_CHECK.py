from fractions import Fraction as F
from itertools import product
import random
from collections import Counter

rng = random.Random(182)
counts = Counter()
C = F(1,8)

def dot(x,y):
    return sum((a*b for a,b in zip(x,y)), F(0))

def mv(a,x):
    return [dot(row,x) for row in a]

def transpose(a):
    return list(map(list,zip(*a)))

def add(x,y):
    return [a+b for a,b in zip(x,y)]

def sm(c,x):
    return [c*a for a in x]

def mat_gram(rows):
    cols=transpose(rows)
    return [[dot(x,y) for y in cols] for x in cols]

def rows_for(k,leaves):
    rows=[]
    depths=[]
    for lev in range(k):
        s=k-1-lev
        for parent in range(2**lev):
            row=[]
            for leaf in leaves:
                if leaf//2**(k-lev) != parent: row.append(F(0))
                else: row.append(F(1 if (leaf>>s)&1==0 else -1,2**s))
            rows.append(row)
            depths.append(s)
    return rows, depths

def rank(a):
    a=[list(map(F,r)) for r in a]
    m=len(a); n=len(a[0]) if m else 0; j=0
    for k in range(n):
        t=next((i for i in range(j,m) if a[i][k]),None)
        if t is None: continue
        a[j],a[t]=a[t],a[j]
        v=a[j][k]
        a[j]=[z/v for z in a[j]]
        for i in range(j+1,m):
            v=a[i][k]
            if v: a[i]=[x-v*y for x,y in zip(a[i],a[j])]
        j+=1
        if j==m: break
    return j

def check(name,condition):
    if not condition: raise AssertionError(name)
    counts[name]+=1

# Full layers: exact row orthogonality and sharp row norms.
for k in range(1,7):
    rows,s=rows_for(k,list(range(2**k)))
    for i,r in enumerate(rows):
        check('full_layer_row_norm',dot(r,r)==F(2,2**s[i]))
        check('full_layer_constant_kernel',sum(r)==0)
        for j in range(i):
            check('full_layer_row_orthogonality',dot(r,rows[j])==0)
    # Full-layer Gram has rank one less than the number of hidden profiles.
    check('full_layer_rank',rank(rows)==2**k-1)
    # Endpoint zero for a nonzero constant hidden coefficient vector.
    et=mat_gram(rows)
    d=2**k
    gh=[[C*(i==j)-C*C*et[i][j] for j in range(d)] for i in range(d)]
    a=[F(1)]*d
    t=mv(gh,a)
    check('full_layer_endpoint_blind',all(z==0 for z in mv(rows,t)))
    check('full_layer_hidden_nonzero',dot(a,t)==C*d)
    check('full_layer_innovation_nonzero',any(t))

# Rational comparison model: (regional Haar coords, hidden coefficients),
# with block metric diag(I,G_h); raw profile Pi_i = (C eta_i, h_i).
# Each cut acts as the rank-one projector on Pi_i on this finite span.
for k in range(1,7):
    candidates=list(range(0,2**k,2))
    for d in sorted(set([1, min(2,len(candidates)),len(candidates)//2 or 1,len(candidates)])):
        for _ in range(4):
            leaves=rng.sample(candidates,d)
            rows,s=rows_for(k,leaves)
            eta=transpose(rows)
            et=mat_gram(rows)
            gh=[[C*(i==j)-C*C*et[i][j] for j in range(d)] for i in range(d)]
            terminal=[r for r,ss in zip(rows,s) if ss==0]
            check('selected_terminal_gram_identity',mat_gram(terminal)==[[F(i==j) for j in range(d)] for i in range(d)])
            check('selected_endpoint_rank',rank(rows)==d)
            for i in range(d):
                for j in range(d):
                    check('raw_profile_gram',C*C*et[i][j]+gh[i][j]==C*(i==j))
            for trial in range(5):
                a=[F(rng.randint(-3,3),rng.randint(1,4)) for i in range(d)]
                t=mv(gh,a)
                ein=dot(a,t)
                # Explicit projected input and reflection on independent coordinate space.
                v=[F(0)]*len(rows)
                hidden=a[:]
                for j in range(d):
                    z=C*dot(eta[j],v)+mv(gh,hidden)[j]
                    factor=z/C
                    v=add(sm(-1,v),sm(2*factor*C,eta[j]))
                    hidden=sm(-1,hidden)
                    hidden[j]+=2*factor
                    # Exact energy conservation at each step.
                    check('word_energy',dot(v,v)+dot(hidden,mv(gh,hidden))==ein)
                sign=(-1)**(d-1)
                pred=sm(2*sign,mv(rows,t))
                check('endpoint_formula',v==pred)
                check('endpoint_original_bound',dot(v,v)>=F(3,8)*ein)
                check('endpoint_sharp_uniform_bound',dot(v,v)>=F(7,16)*ein)
                check('frame_lower_bound',dot(t,t)>=F(3,32)*ein)

# Full half-layer: orthogonality of ancestor rows after restricting to one child
# per terminal parent. Gives exact spectral interval [1,3/2].
for k in range(1,7):
    rows,s=rows_for(k,list(range(0,2**k,2)))
    anc=[(r,ss) for r,ss in zip(rows,s) if ss>0]
    for i,(r,ss) in enumerate(anc):
        check('half_layer_ancestor_norm',dot(r,r)==F(1,2**ss))
        check('half_layer_constant_kernel',sum(r)==0)
        for rr,_ in anc[:i]:check('half_layer_ancestor_orthogonal',dot(r,rr)==0)
    et=mat_gram(rows); a=[F(1)]*len(et)
    check('half_layer_minimum_eigenvalue',mv(et,a)==a)
    gh=[[C*(i==j)-C*C*et[i][j] for j in range(len(et))] for i in range(len(et))]
    t=mv(gh,a); v=sm(2,mv(rows,t))
    check('half_layer_bound_attained',dot(v,v)==F(7,16)*dot(a,t))

# Population-only collision on a four-dimensional selected bank (k=3).
rows,_=rows_for(3,[0,2,4,6]); et=mat_gram(rows)
gh=[[C*(i==j)-C*C*et[i][j] for j in range(4)] for i in range(4)]
a=list(map(F,[1,-1,1,-1])); b=list(map(F,[1,-1,-1,1]))
ta,tb=mv(gh,a),mv(gh,b)
va,vb=sm(-2,mv(rows,ta)),sm(-2,mv(rows,tb))
check('population_collision_equal_energy',dot(a,ta)==dot(b,tb)>0)
check('population_collision_orthogonal',dot(a,tb)==0)
check('population_collision_distinct_vectors',va!=vb and va!=sm(-1,vb))
check('population_collision_identical_all_coordinates',[z*z for z in va]==[z*z for z in vb])
check('population_collision_eigenvalue',ta==sm(F(13,128),a) and tb==sm(F(13,128),b))

# Rational no-root quotient bound: lambda<=1/3<49/144. In an unnormalised
# active-plane basis (e,h), Gram diag(1,lambda(1-lambda)); P and Q projections.
# Test inequality 12*(E(Q_a x)+E(Q_b x)) >= 5*E(x).
for l in [F(1,4),F(5,32),F(1,8)]+[F(i,3*i+1) for i in range(1,40)]:
    g=l*(1-l)
    def en(x):return x[0]*x[0]+g*x[1]*x[1]
    def pb(x):return [l*x[0]+g*x[1],x[0]+(1-l)*x[1]]
    for a,b in product(range(-3,4),repeat=2):
        x=[F(a),F(b)]; v=add(x,sm(-1,pb(x)))
        check('quotient_rational_bound',12*(g*x[1]**2+en(v))>=5*en(x))

# Same rational model verifies restricted polynomial dark projection/reflection
# on active plane plus one regional-dark and one common mode and exterior mode.
for l in [F(5,32),F(1,4),F(1,8)]:
    # Diagonal M eigenvalues [0,1,l,0,0]; first three in P.
    mus=[F(0),F(1),l,F(0),F(0)]
    ps=[1,1,1,0,0]
    diag=[p*(m-l)*(m-1)/l for m,p in zip(mus,ps)]
    check('dark_projector_exact',diag==[1,0,0,0,0])
    check('dark_reflection_involution',all((1-2*v)**2==1 for v in diag))

for name,n in sorted(counts.items()): print(f'{name}: {n} PASS')
print('TOTAL',sum(counts.values()),'PASS')
print('All tests are exact Fraction arithmetic in finite comparison coordinates; no Lean compilation.')
