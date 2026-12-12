from fractions import Fraction as F
from itertools import product
from random import Random
rng=Random(94)
counts={}
def check(group, condition):
    assert condition, group
    counts[group]=counts.get(group,0)+1

def words(q,n): return list(product(range(q),repeat=n))
def prefix(w,x): return x[:len(w)]==w
def block(q,w,x,y):
    if not (prefix(w,x) and prefix(w,y)): return 0
    return q-1 if x[len(w)]==y[len(w)] else -1

def cut(q,w,L):
    if len(w)==L or rng.randrange(3)==0: return [w],[]
    leaves=[]; inner=[w]
    for i in range(q):
        a,b=cut(q,w+(i,),L); leaves+=a; inner+=b
    return leaves,inner

for q,L in [(2,5),(3,3),(4,3)]:
    pts=words(q,L); weight=F(1,q**(2*L))
    all_inner=[w for n in range(L) for w in words(q,n)]
    for _ in range(6):
        leaves,inner=cut(q,(),L)
        remain=[w for w in all_inner if w not in inner]
        collision=sum(F(1,q**(2*len(w))) for w in leaves)
        check('complete-cut mass',sum(F(1,q**len(w)) for w in leaves)==1)
        gain=sum(F(q-1,q**(2*len(w))) for w in inner)
        check('scaled telescope',gain+q*collision==q)
        # Direct kernel entries; no spectral eigenvalue formula used.
        err=0; coarse=0; cross=0
        for x in pts:
            for y in pts:
                c=sum(block(q,w,x,y) for w in inner)
                r=sum(block(q,w,x,y) for w in remain)
                err+=r*r; coarse+=c*c; cross+=c*r
        check('direct scaled Green norm',coarse*weight==gain)
        check('direct finite residual',err*weight==q*(collision-F(1,q**L)))
        check('orthogonality of retained and omitted kernel',cross==0)
        for w in all_inner:
            children=[F(1,q**(len(w)+1))]*q
            actual=sum(children[i]*children[j]*(q-1 if i==j else -1)**2 for i in range(q) for j in range(q))
            check('local weighted block balance',actual+q*sum(m*m for m in children)==q*F(1,q**(2*len(w))))
    for n in range(L+1):
        for _ in range(4):
            data={w:F(rng.randrange(-9,10),rng.randrange(1,8)) for w in pts}
            def mean(v,d): return {w:sum(v[w+(i,)] for i in range(q))/q for w in words(q,d-1)}
            v=data
            for d in range(L,n,-1): v=mean(v,d)
            for w in words(q,n):
                check('iterated cylinder mean',v[w]==sum(data[x] for x in pts if prefix(w,x))/q**(L-n))
    for n in range(L):
        rate=(q-1)*q**n
        for w in words(q,n):
            modes=[[-1 if i==0 else int(i==j) for i in range(q)] for j in range(1,q)]
            matrix=[[F(v[i],rate) for v in modes] for i in range(1,q)]
            check('contrast coordinate trace',sum(matrix[i][i] for i in range(q-1))==F(q-1,rate))
            for i in range(q-1):
                for j in range(q-1): check('contrast inverse entry',matrix[i][j]==F(int(i==j),rate))
m=[F(1,2),F(1,3),F(1,6)]; actual=sum(m[i]*m[j]*(2 if i==j else -1)**2 for i in range(3) for j in range(3))/4
check('nonuniform counterexample',actual==F(13,24) and F(3,4)*(1-sum(x*x for x in m))==F(11,24))
for g,n in counts.items(): print(f'{g}: {n} PASS')
print(f'TOTAL: {sum(counts.values())} PASS')
