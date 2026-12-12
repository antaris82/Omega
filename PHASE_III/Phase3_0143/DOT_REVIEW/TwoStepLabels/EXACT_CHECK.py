from fractions import Fraction as Q
c,d = Q(4,5),Q(3,5)
count = 0

def check(ok):
    global count
    assert ok
    count += 1

def add(*terms):
    out={}
    for s,x in terms:
        for j,a in x.items():
            out[j]=out.get(j,0)+s*a
    return {j:a for j,a in out.items() if a}

def prod(a,b):
    return sum(x*b.get(j,0) for j,x in a.items())

def step(x):
    return add(*((v,{0:c,1:d} if i==0 else {0:-d,1:c} if i==-1 else {i+1:1}) for i,v in x.items()))

def run(n,x):
    for _ in range(n):
        x=step(x)
    return x

core={0:Q(1)}
def held(k):
    return {2*k+1:c,2*k+2:Q(1)}
def bypass(k):
    return {2*k+1:Q(-1),2*k+2:c}
inp={-1:Q(1),-2:-c}
sigma2=1+c*c
check(run(2,core)==add((c*c,core),(d,held(0))))
check(run(2,inp)==bypass(0))
check(prod(run(1,inp),core)**2/sigma2==Q(9,41))
check(prod(run(1,inp),held(0))**2/sigma2**2==Q(256,1681))
for k in range(20):
    check(prod(held(k),held(k))==sigma2)
    check(prod(bypass(k),bypass(k))==sigma2)
    check(run(2,held(k))==held(k+1))
    check(run(2,bypass(k))==bypass(k+1))
    for j in range(20):
        check(prod(held(k),bypass(j))==0)
        check(prod(held(k),held(j))==(sigma2 if k==j else 0))
        check(prod(bypass(k),bypass(j))==(sigma2 if k==j else 0))
    n=k+1
    odd=run(2*n+1,inp)
    check(sum(prod(odd,held(j))**2/sigma2**2 for j in range(n+1))==Q(881,1681))
    check(prod(run(2*n,core),core)**2==c**(4*n))
for m in range(2,13):
    B=[{j:Q(1)} for j in range(-m,1)]
    H=run(m,core)
    a=c**m
    out={j:x for j,x in H.items() if j>0}
    g={j:-prod(run(m,{j:Q(1)}),core) for j in range(-m,0)}
    check(prod(out,out)==1-a*a==prod(g,g))
    check(run(m,g)==add((-(1-a*a),core),(a,out)))
    for i,x in enumerate(B):
        assert all(0<=j<=m for j in run(m,x))
        for k,y in enumerate(B):
            check(prod(run(m,x),run(m,y))==(1 if i==k else 0))
print(f'PASS: {count} exact rational checks')
