from fractions import Fraction as F

def mul(a,b):
    return tuple(tuple(sum(x*y for x,y in zip(row,col)) for col in zip(*b)) for row in a)

def sub(a,b):
    return tuple(tuple(x-y for x,y in zip(a0,b0)) for a0,b0 in zip(a,b))

def scale(k,a):
    return tuple(tuple(k*x for x in row) for row in a)

def power(a,n,unit):
    if n==0:
        return unit
    b=power(mul(a,a),n//2,unit)
    return mul(a,b) if n%2 else b

def rank(x,g):
    r=tuple(sum(a*b for a,b in zip(x,col)) for col in zip(*g))
    n=sum(a*b for a,b in zip(x,r))
    return tuple(tuple(a*b/n for b in r) for a in x)

def basis(i,n):
    return tuple(F(i==j) for j in range(n))

def eye(n):
    return tuple(basis(i,n) for i in range(n))

def col(a,j):
    return tuple(row[j] for row in a)

def sq(x,g):
    return sum(a*sum(b*c for b,c in zip(x,row)) for a,row in zip(x,g))

checks=0
for p in range(2,13):
    for s in range(2,13):
        a=F(1,p**s)
        r=2*a*a
        q=1-r
        d=q*q+r*r
        phi_sin=2*q*r/d
        g=((1,0,a),(0,1,a),(a,a,1))
        assert 1-2*a*a>0
        A,B,M=(rank(basis(i,3),g) for i in range(3))
        E=sub(eye(3),sub(sub(eye(3),A),B))
        assert mul(A,B)==scale(0,E) and mul(B,A)==scale(0,E)
        F0=mul(E,sub(scale(2,M),eye(3)))
        v=col(F0,0)
        assert v==(-q,r,0)
        assert sq(v,g)==d>0
        adj_F0=mul(sub(scale(2,M),eye(3)),E)
        bridge=scale(1/d,mul(F0,mul(A,adj_F0)))
        assert bridge==rank(v,g) and mul(bridge,bridge)==bridge
        assert mul(E,bridge)==bridge and mul(bridge,E)==bridge
        Ra=sub(scale(2,A),eye(3))
        Rv=sub(scale(2,bridge),eye(3))
        U=mul(Rv,Ra)
        assert mul(E,Ra)==mul(Ra,E)
        assert mul(E,Rv)==mul(Rv,E)
        assert col(U,0)==((q*q-r*r)/d,-phi_sin,0)
        assert phi_sin<=F(32,7)*a*a and phi_sin>=F(7,2)*a*a
        cross=scale(1/(a*a),mul(B,mul(M,A)))
        assert col(cross,0)==basis(1,3)
        reverse=scale(1/(a*a),mul(A,mul(M,B)))
        swap=sub(eye(3),sub(sub(E,cross),reverse))
        assert mul(swap,swap)==eye(3) and col(swap,0)==basis(1,3)
        checks+=18
        for n in (1,2,3,7,12,25):
            for word in (power(U,n,eye(3)),mul(Ra,power(U,n,eye(3)))):
                x=col(word,0)
                assert x[2]==0 and sq(x,g)==1
                assert x[1]**2<=n*n*phi_sin**2
                checks+=3
        if (p,s)==(2,2):
            assert phi_sin==F(7,25)
            assert col(power(U,6,eye(3)),0)[1]**2>F(98,100)
            checks+=2
for p in range(2,13):
    for f in range(p+1,p+16):
        lam=F((p-1)*(f-p),p*p*(f-1))
        g=((1,lam,0),(lam,lam,0),(0,0,1))
        u,pi,b=(basis(i,3) for i in range(3))
        xi=(-lam,F(1),F(0))
        Q=rank(pi,g)
        L=rank(xi,g)
        E=sub(eye(3),sub(sub(eye(3),L),rank(b,g)))
        y=tuple(sum(x*z for x,z in zip(row,xi)) for row in mul(sub(eye(3),E),sub(scale(2,Q),eye(3))))
        assert sq(y,g)/sq(xi,g)==4*lam*(1-lam)
        checks+=1
        if (p,f)==(2,3):
            assert 4*lam*(1-lam)==F(7,16)
            checks+=1
print(f'PASS {checks} exact rational checks on bridge, rank exchange, all prefixes and primitive leakage')
