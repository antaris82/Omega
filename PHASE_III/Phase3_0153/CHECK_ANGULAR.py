"""Independent finite-model counterchecks; not a kernel proof."""
from fractions import Fraction as F
import math
import numpy as np

n=0
for p in range(2,31):
    for f in range(p+1,61):
        for k in range(1,9):
            lam=F(f-p,(p+1)*(f-1))*(1-F(1,p**(2*k)))
            for q in (p,f):
                cap=max(F(1,q+1),F(q-2,3*(q-1)))
                assert 0<lam<cap<=F(1,3)
                n+=1
print('Exact rational arity cap checks:',n)

rng=np.random.default_rng(153)
def angle_sum(Y, q):
    sv=np.linalg.svd(Y[:q,:],compute_uv=False)
    # Add zero singular values when the target dimension is smaller.
    return np.arcsin(np.clip(sv,0,1)).sum()
count=0
for _ in range(800):
    n=12;q=int(rng.integers(2,10));d=int(rng.integers(1,n-q+1))
    Y=np.zeros((n,d));Y[q:,:]=np.linalg.qr(rng.normal(size=(n-q,d)))[0]
    budget=0.
    for _ in range(12):
        a=np.zeros(n);b=np.zeros(n);a[:q]=rng.normal(size=q);b[q:]=rng.normal(size=n-q);a/=np.linalg.norm(a);b/=np.linalg.norm(b)
        lam=rng.uniform(0,1/3);theta=2*math.asin(math.sqrt(lam))
        w=math.sqrt(lam)*a+math.sqrt(1-lam)*b
        old=angle_sum(Y,q)
        Y=2*np.outer(w,w@Y)-Y
        new=angle_sum(Y,q)
        assert abs(new-old)<=theta+1e-6,(new,old,theta)
        budget+=theta;assert new<=budget+1e-6
        count+=1
print('Floating point angular increment counterchecks:',count)
# Sharpness in an abstract model: orthogonal, independent planes, rotate each by the same angle.
for d in range(1,15):
    for theta in (0.01,0.2,0.7,1.1,math.pi/2):
        Y=np.vstack([math.sin(theta)*np.eye(d),math.cos(theta)*np.eye(d)])
        assert abs(angle_sum(Y,d)-d*theta)<1e-6
print('Abstract independent-plane equality checks:',14*5)

# Sparse logical-load bound: exact supports, random plane rotations in the rotating frame.
for case in range(400):
    n=24;N=int(rng.integers(1,80));pairs=[rng.choice(n,2,replace=False) for _ in range(N)]
    loads=np.bincount(np.concatenate(pairs),minlength=n);Delta=int(max(loads));delta=.2/(math.sqrt(2)*Delta)
    U=np.eye(n);A=np.zeros((n,n))
    for pair in pairs:
        t=rng.uniform(-delta,delta);c=math.cos(t);s=math.sin(t)
        E=np.array([[c,-s],[s,c]])
        U[pair,:]=E@U[pair,:];A[np.ix_(pair,pair)]+=abs(E-np.eye(2))
    b=math.sqrt(2)*Delta*delta
    assert np.linalg.norm(A,2)<=b+1e-12
    assert np.linalg.norm(U-np.eye(n),2)<=b/(1-b)+1e-12
print('Floating point logical-load checks: 400')
for q in (2,3,4,5,6,8,16):
    cap=max(F(1,q+1),F(q-2,3*(q-1)))
    t=2*math.asin(math.sqrt(float(cap)))
    print(f'q={q:2d} lambda_cap={str(cap):>5s} exact_transfer_r_over_d>{math.pi/(2*t):.8f} full_eps_0.1_r_over_d>{math.asin(1-0.1**2/2)/t:.8f}')
