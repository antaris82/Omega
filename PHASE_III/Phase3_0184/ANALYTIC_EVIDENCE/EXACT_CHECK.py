from fractions import Fraction as F
from itertools import product
from collections import Counter
c=F(-3,4); q=1-c*c
counts=Counter()
def ck(name,test):
    assert test,name
    counts[name]+=1
def step(a,h):return c*a-q*h,a+c*h
def cyclic_output(b):
    # Solve h_j=-b_j+c*h_(j+1) by backward recurrence.
    t=F(0)
    for v in reversed(b):t=-v+c*t
    h=t/(1-c**len(b)); tail=h; hs=[None]*len(b)
    for j in reversed(range(len(b))):hs[j]=tail;tail=-b[j]+c*tail
    assert tail==h
    a=[c*v+q*t for v,t in zip(b,hs)]
    for x,y in zip(a,b):
        u,h=step(x,h);ck('cyclic_port_exact',u==y)
    ck('cyclic_port_exact',h==tail)
    return a,tail
def mom(a,k):return sum(a[j]*a[(j+k)%len(a)] for j in range(len(a)))/len(a)
def sharp(b,origin):
    p=m=F(0)
    for j in range(origin,len(b)+origin,2):
        u,v=b[j%len(b)],b[(j+1)%len(b)];p+=(u+v)**2/2;m+=(u-v)**2/2
    return p/len(b),m/len(b)
for b in product(map(F,[-1,0,1]),repeat=4):
    a,h=cyclic_output(b)
    for k in range(4):ck('moment_conservation',mom(a,k)==mom(b,k))
    s0,s1=sharp(b,0),sharp(b,1)
    ck('pairing_average',tuple((x+y)/2 for x,y in zip(s0,s1))==((mom(a,0)+mom(a,1))/2,(mom(a,0)-mom(a,1))/2))
    for s in [s0,s1]:ck('sharp_total',sum(s)==mom(a,0))
b=list(map(F,[1,1,0,0]));a,h=cyclic_output(b)
print('parity witness input',a,'initial memory',h,'output',b,'origin0',sharp(b,0),'origin1',sharp(b,1))
# Pure calibrated blocks; classify only if exactly one score exceeds half a unit.
# Full exact port, no reset; a block of 10 steps bounds its transient uniformly for |h0|<=4.
ck('transient_bound',8*q*abs(c)**10<F(1,4))
def classify(u,v):
    p=(u+v)**2/4;m=(u-v)**2/4
    return (int(p>F(1,2) and m<=F(1,2)),int(m>F(1,2) and p<=F(1,2)))
for h0 in map(F,range(-4,5)):
  for labels in product(range(3),repeat=3):
    for lens in [(10,12,16),(12,20,22),(2,8,30)]:
      h=h0
      for lab,L in zip(labels,lens):
        b=[]
        for j in range(L):
          v=F(1 if lab==1 else (-1)**j if lab==2 else 0)
          u,h=step(v,h);b.append(u);ck('bounded_memory',abs(h)<=4)
        wanted=(int(lab==1),int(lab==2))
        err=0
        for j in range(0,L,2):
          got=classify(b[j],b[j+1]);err+=got!=wanted
          if j>=10:ck('calibrated_settled_pair',got==wanted)
        ck('calibrated_seam_count',err<=5)
# Writer exchanges two source phase lines with register sum lines. Independent incoming differences persist.
for u,v,r,s,t,w in product(map(F,[-2,-1,0,1,2]),repeat=6):
    a,d=(u+v)/2,(u-v)/2; rp,rm=(r+s)/2,(r-s)/2; tp,tm=(t+w)/2,(t-w)/2
    out=(rp+tp,rp-tp,a+rm,a-rm,d+tm,d-tm)
    ck('writer_energy',sum(x*x for x in out)==u*u+v*v+r*r+s*s+t*t+w*w)
    ck('matched_record_provenance',((out[2]+out[3])/2,(out[4]+out[5])/2)==(a,d))
    ck('foreign_difference_preserved',((out[2]-out[3])/2,(out[4]-out[5])/2)==(rm,tm))
# Capacity-free auxiliary counters; independent drain and bounded residual for all rational intensities.
for init in [F(0),F(1,3),F(9,10)]:
  for vals in product([F(0),F(1,5),F(3,2),F(7),F(123,10)],repeat=4):
    r=init;C=0;total=init
    for e in vals:
      u=r+e;n=u.numerator//u.denominator;r=u-n;C+=n;total+=e
      ck('unrestricted_count_balance',0<=r<1 and C+r==total)
for k,v in sorted(counts.items()):print(k,v)
print('TOTAL',sum(counts.values()),'PASS')
