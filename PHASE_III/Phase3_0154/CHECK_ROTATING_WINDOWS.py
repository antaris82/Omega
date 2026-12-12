"""Finite numerical counterchecks of the analytical rotating-window bound."""
import numpy as np
import math
rng=np.random.default_rng(154)
worst=0.; worst_tri=0.
for _ in range(240):
    n=int(rng.integers(3,13));m=int(rng.integers(2,30)); L=math.ceil(math.log2(m))
    V=np.eye(n); frames=[]; T=[]; pairs=[]; angles=[]
    for j in range(m):
        pair=rng.choice(n,2,replace=False); angle=rng.uniform(-np.pi,np.pi)
        q=np.eye(n)[:,pair]; frames.append(V.T@q)
        def rot(theta):return np.array([[np.cos(theta),-np.sin(theta)],[np.sin(theta),np.cos(theta)]])
        t=np.eye(n)+q@(rot(angle)-np.eye(2))@q.T
        V=t@V;T.append(t);pairs.append(q);angles.append(angle)
    A=np.vstack([q.T for q in frames]);G=A@A.T
    delta_load=np.linalg.norm(A,2)**2
    K=G.copy()
    for j in range(m):K[2*j:2*j+2,2*j:]=0
    k=np.linalg.norm(K,2); assert k<=L*delta_load+1e-10
    worst_tri=max(worst_tri,k/(L*delta_load))
    tol=.3/(delta_load*L); U=np.eye(n); actual_delta=0.
    for t,q,angle in zip(T,pairs,angles):
        u=np.eye(n)+q@(rot(angle+rng.uniform(-tol,tol))-np.eye(2))@q.T
        actual_delta=max(actual_delta,np.linalg.norm(u-t,2));U=u@U
    b=actual_delta*delta_load/(1-actual_delta*k)
    err=np.linalg.norm(U-V,2)
    assert err<=b+1e-10
    worst=max(worst,err/b)
print('PASS cases=240; max error/bound=',format(worst,'.9f'),'; max triangular/log bound=',format(worst_tri,'.9f'))
