from fractions import Fraction as F
from itertools import product

count = 0
def check(condition):
    global count
    assert condition, count
    count += 1

def mat(n, f): return tuple(tuple(F(f(i,j)) for j in range(n)) for i in range(n))
def add(a,b): return mat(len(a), lambda i,j:a[i][j]+b[i][j])
def scale(s,a): return mat(len(a),lambda i,j:s*a[i][j])
def sub(a,b): return add(a,scale(-1,b))
def mul(a,b): return mat(len(a),lambda i,j:sum(x*y for x,y in zip(a[i],(r[j] for r in b))))
def tr(a): return tuple(zip(*a))
def dot(a,b): return sum(x*y for x,y in zip(a,b))
def outer(a,b): return mat(len(a),lambda i,j:a[i]*b[j])
def comm(a,b): return sub(mul(a,b),mul(b,a))
def sigma(n,k): return (-k,)+tuple(int(i<=k) for i in range(1,n))
def inc(n,k): return (-1,)+tuple(int(i==k) for i in range(1,n))
def R(n,k):
    a=mat(n,lambda i,j:0)
    for i in range(1,k+1): a=add(a,outer(inc(n,i),inc(n,i)))
    return a
def Q(n,k):
    s=sigma(n,k)
    return scale(F(1,dot(s,s)),outer(s,s))
def P(n,k): return sub(R(n,k),scale(k+1,Q(n,k)))

def tests_history():
    for n in range(3,13):
        for k in range(1,n-1):
            m=k+1; q,p=Q(n,m),P(n,m); old=Q(n,k)
            c=comm(R(n,m),R(n,k)); mix=outer(inc(n,m),inc(n,m))
            x=mul(p,mul(mix,q)); y=mul(q,mul(mix,p)); j=sub(q,p); z=mat(n,lambda i,j:0)
            u=add(q,p); t=add(x,y); d=k*(k+2); lam=F(k*(k+2),m*m)
            for test in [mul(q,q)==q,mul(p,p)==p,mul(p,q)==z,mul(q,p)==z,
                         mul(mul(q,old),q)==scale(lam,q),c==scale(m*m,comm(q,old)),
                         mul(j,j)==u,j==sub(scale(2,q),u),c==scale(m,sub(x,y)),
                         mul(c,j)==scale(m,t),mul(j,c)==scale(-1,mul(c,j)),tr(t)==t,
                         tr(c)==scale(-1,c),mul(x,x)==z,mul(y,y)==z,
                         mul(c,mul(c,c))==scale(-d,c),mul(mul(c,j),mul(c,j))==scale(-1,mul(c,c)),
                         comm(P(n,m),P(n,k))==z]: check(test)
            # Distinguish the old coordinate metric from the primitive selected edge metric.
            s,t=sigma(n,k),sigma(n,m)
            def drops(a,h):return tuple(a[i]-a[0] for i in range(1,h+1))
            for h in range(m,n):
                a,b=drops(s,h),drops(t,h)
                le=F(dot(a,b)**2,dot(a,a)*dot(b,b))
                check(le != lam)
                if h==m:check(le==F(k*(m+1)**2,m*(1+k*(m+2))))
                # The energy projection onto selected edge coordinates commutes with nested selections.
                e1=mat(h,lambda i,j:int(i==j and i<k));e2=mat(h,lambda i,j:int(i==j and i<m))
                check(comm(e1,e2)==mat(h,lambda i,j:0))

def schur(a,i):
    keep=[j for j in range(len(a)) if j!=i]
    return tuple(tuple(a[j][k]-a[j][i]*a[i][k]/a[i][i] for k in keep) for j in keep)

def tests_extraction():
    # Star with two individually appended pendant edges per vertex. The exterior has no fixed values.
    for b in range(1,7):
        for vals in product((-2,0,3),repeat=min(b+1,4)):
            g=tuple(F(vals[i%len(vals)]) for i in range(b+1))
            n=b+1; edges=[(0,i) for i in range(1,n)]
            full=edges+[(i,n+i) for i in range(n)]+[(n+i,2*n+i) for i in range(n)]
            G=g+g+g
            E=sum((G[i]-G[j])**2 for i,j in full)
            check(E==sum((g[0]-g[i])**2 for i in range(1,n)))
            check(all(G[i]==G[j] for i,j in full[b:]))
            # Exact Schur elimination of one exterior chain at a time.
        a=mat(3*n,lambda i,j:sum((int(i==u)-int(i==v))*(int(j==u)-int(j==v)) for u,v in full))
        while len(a)>n:a=schur(a,len(a)-1)
        check(a==R(n,b))
        check(schur(a,0)==tuple(tuple(P(n,b)[i][j] for j in range(1,n)) for i in range(1,n)))
    # Schur of two joined primitive edges is nonzero; eliminating each separately gives zero.
    a=outer(inc(3,1),inc(3,1));b=outer(inc(3,2),inc(3,2))
    check(schur(add(a,b),0)!=add(schur(a,0),schur(b,0)))
    # Additional exterior terminal changes the minimized response; free exterior does not.
    chain=add(outer((-1,1,0),(-1,1,0)),outer((0,-1,1),(0,-1,1)))
    check(schur(chain,1)==((F(1,2),F(-1,2)),(F(-1,2),F(1,2))))

if __name__=='__main__':
    tests_history();tests_extraction()
    print('PASS R160 exact rational finite-model assertions:',count)
    print('Finite model checks only, not Lean elaboration or a proof of infinite-sector spectral claims.')
