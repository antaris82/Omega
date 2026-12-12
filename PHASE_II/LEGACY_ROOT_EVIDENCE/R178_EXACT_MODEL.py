from fractions import Fraction as F
from itertools import product
import sympy as s

def mode(v,b,e):
    E=[(v[:-1],v[-1])]+[(v,i) for i in range(b)]
    signs={f:(-1 if j==0 else 1) for j,f in enumerate(E)}
    return {f:F(f==e)-F(signs[e]*signs[f],b+1) for f in E}

def vectors(b,c,d):
    v=(9,);w=v+(0,);x=w+(0,);e=(v,0);f=(w,0)
    return [mode(v,b,e),mode(w,c,e),mode(w,c,f),mode(x,d,f)]

def dot(a,b):return sum(x*b.get(e,0) for e,x in a.items())
def trace(a,root,q,N):
    return {p:-sum((a.get((root+p[:n],p[n]),F(0)) for n in range(N)),F(0)) for p in product(range(q),repeat=N)}
def energy(a,b,q,N):
    res=F(0)
    for n in reversed(range(N)):
        am={p:sum((a[p+(i,)] for i in range(q)),F(0))/q for p in product(range(q),repeat=n)}
        bm={p:sum((b[p+(i,)] for i in range(q)),F(0))/q for p in product(range(q),repeat=n)}
        res+=F(q-1,q)*sum((a[p]-am[p[:-1]])*(b[p]-bm[p[:-1]]) for p in a)
        a,b=am,bm
    return res

def matrices(b,c,d,q,root=(9,)):
    V=vectors(b,c,d);V=V if c>1 else [V[0],V[1],V[3]]
    ts=[trace(a,root,q,3) for a in V]
    G=s.Matrix([[dot(a,b) for b in V] for a in V]);H=s.Matrix([[energy(a,b,q,3) for b in ts] for a in ts]);return G,H,2*H-G

def inertia(A):
    A=s.Matrix(A);pos=neg=0
    while A.rows:
        i=next((i for i in range(A.rows) if A[i,i]),None)
        if i is None:
            pair=next(((i,j) for i in range(A.rows) for j in range(i+1,A.rows) if A[i,j]),None)
            if pair is None:return pos,neg,A.rows
            i,j=pair;T=s.eye(A.rows);T[j,i]=1;A=T.T*A*T
        if i!=0:A.row_swap(0,i);A.col_swap(0,i)
        p=A[0,0];pos+=int(bool(p>0));neg+=int(bool(p<0));A=A[1:,1:]-A[1:,0]*A[0,1:]/p
    return pos,neg,0
def schur(f,q,N):
    data={p:(x,F(0)) for p,x in f.items()}
    for n in reversed(range(N)):
        nextdata={}
        for p in product(range(q),repeat=n):
            children=[data[p+(i,)] for i in range(q)]
            mean=sum((x for x,e in children),F(0))/q
            val=sum((e+F(q-1,q)*(x-mean)**2 for x,e in children),F(0))
            nextdata[p]=(mean,val)
        data=nextdata
    return data[()][1]

if __name__=='__main__':
    from collections import Counter
    cnt=Counter(); ex={}; checks=0
    for b,c,d in product(range(1,6),repeat=3):
      for q in range(2,7):
        V=vectors(b,c,d);V=V if c>1 else [V[0],V[1],V[3]]
        ts=[trace(x,(9,),q,3) for x in V]
        G,H,T=matrices(b,c,d,q);k=inertia(T);cnt[k]+=1;ex.setdefault(k,(b,c,d,q))
        assert inertia(G)==(len(V),0,0);checks+=1
        assert inertia(H)[1]==0;checks+=1
        assert inertia(G-H)==(len(V),0,0);checks+=1
        leak=H-H*G.inv()*H
        assert inertia(leak)[1]==0;checks+=1
        assert leak.rank()==H.rank();checks+=1
        es=[schur(f,q,3) for f in ts]
        for i,f in enumerate(ts):
          for j,g in enumerate(ts):
            e=schur({p:f[p]+g[p] for p in f},q,3)
            assert H[i,j]==(e-es[i]-es[j])/2;checks+=1
    print('R178 EXACT PASS',checks,'assertions; 625 configurations; congruence inertia',dict(cnt))
    print('Examples',ex)
    for root,q in [((9,),2),((9,),3),((9,),4),((9,),5),((9,0),2),((9,0,0),2)]:
        G,H,T=matrices(2,3,2,q,root)
        print('b,c,d=2,3,2, root=',root,'q=',q,'inertia',inertia(T),'H',H,'leak rank',(H-H*G.inv()*H).rank())
    b,c,d,q=4,1,5,2
    G,H,T=matrices(b,c,d,q)
    print('degenerate example',G,H,T,'kernel',T.nullspace())
