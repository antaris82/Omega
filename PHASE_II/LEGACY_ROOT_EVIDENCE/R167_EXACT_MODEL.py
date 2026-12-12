from fractions import Fraction as Q
from itertools import product
from collections import Counter
C=Counter()
def ck(k,x):
    assert x,(k,C[k])
    C[k]+=1
def dot(x,y): return sum((a*b for a,b in zip(x,y)),Q(0))
def add(x,y): return tuple(a+b for a,b in zip(x,y))
def scale(t,x): return tuple(t*a for a in x)
def sub(x,y): return add(x,scale(-1,y))
def unit(n,i): return tuple(Q(j==i) for j in range(n))
def projector(n,ids,signs):
    s=tuple(Q(signs[ids.index(i)]) if i in ids else Q(0) for i in range(n))
    def P(x):
        z=tuple(x[i] if i in ids else Q(0) for i in range(n))
        return sub(z,scale(dot(s,x)/len(ids),s))
    return P
def triple(b,c,d):
    n=b+c+d+1
    P=projector(n,[0]+list(range(2,b+2)),[1,-1]+[1]*(b-1))
    Qp=projector(n,[0,1]+list(range(b+2,b+c+1)),[-1,1]+[1]*(c-1))
    R=projector(n,[1]+list(range(b+c+1,n)),[-1]+[1]*d)
    return n,P,Qp,R
for b,c,d in product(range(1,8),repeat=3):
    n,P,Qp,R=triple(b,c,d)
    e,f=unit(n,0),unit(n,1)
    a,B,V,D=P(e),Qp(e),Qp(f),R(f)
    alpha,beta,gamma=Q(b,b+1),Q(c,c+1),Q(d,d+1)
    t=Q(1,c+1)
    ck('middle_pair',dot(B,V)==t)
    ck('middle_coord',B[1]==t and V[0]==t)
    ck('middle_norm',dot(B,B)==beta and dot(V,V)==beta)
    ck('cosine_squared',dot(B,V)**2==beta**2/Q(c*c))
    ck('cross_gram',dot(a,V)==alpha*t and dot(a,D)==0 and dot(B,V)==t and dot(B,D)==t*gamma)
    ck('cross_det',dot(a,V)*dot(B,D)-dot(a,D)*dot(B,V)==alpha*gamma*t*t>0)
    for i in range(n):
        z=unit(n,i)
        ck('chain_transfer',R(Qp(P(z)))==scale(P(z)[0]*t,D))
        ck('outer_disjoint',R(P(z))==scale(0,z))
    ck('mode_transfer',R(Qp(P(a)))==scale(alpha*t,D))
for b,c,d,k in ((2,3,2,3),(3,2,3,2)):
    n,P,Qp,R=triple(b,c,d)
    U=P(unit(n,0)); V=Qp(unit(n,1))
    J=lambda z:scale(2,sub(P(Qp(z)),Qp(P(z))))
    H=lambda z:scale(2,sub(Qp(R(z)),R(Qp(z))))
    JU,HV=J(U),H(V)
    alpha,beta=dot(U,U),dot(V,V)
    r=alpha/Q(c+1)
    ck('half_gram',((dot(U,V),dot(U,HV)),(dot(JU,V),dot(JU,HV)))==((r,r),(-r,r)))
    ck('half_source',dot(U,JU)==0 and dot(JU,JU)==alpha and J(JU)==scale(-1,U))
    ck('half_target',dot(V,HV)==0 and dot(HV,HV)==beta and H(HV)==scale(-1,V))
    ck('rank_one_loss',any(add(U,JU)) and Qp(add(U,JU))==scale(0,U))
    Pi=lambda z:add(scale(dot(z,V)/beta,V),scale(dot(z,HV)/beta,HV))
    T=lambda z:scale(k,Pi(z))
    for x,y in product((Q(-2),Q(-1,3),Q(0),Q(1),Q(5,2)),repeat=2):
        z=add(scale(x,U),scale(y,JU))
        coeff=r/beta
        w=T(z)
        ck('plane_projection',Pi(z)==add(scale(coeff*(x-y),V),scale(coeff*(x+y),HV)))
        ck('spin_intertwining',T(J(z))==H(w))
        ck('energy_isometry',dot(w,w)==dot(z,z))
        ck('orthogonal_residual',dot(sub(z,Pi(z)),V)==0 and dot(sub(z,Pi(z)),HV)==0)
        ck('inverse_coordinates',add(scale((dot(w,V)+dot(w,HV))/(2*k*coeff*beta),U),scale((dot(w,HV)-dot(w,V))/(2*k*coeff*beta),JU))==z)
        ck('reflection_conjugate',T(sub(scale(2,P(z)),z))==H(sub(scale(2,Qp(w)),w)))
print('R167 exact rational model PASS',sum(C.values()),'assertions',dict(C))
