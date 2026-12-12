#!/usr/bin/env python3
"""P55: rational word model and exact polynomial identity counterchecks.

Only Python standard library; no Lean kernel is invoked. Treat the result as
an exact verification OF THE MODEL, not a project-operator theorem.
"""
from fractions import Fraction as F
from itertools import product
import argparse

class P:
    """Tiny Q[q,r] polynomial ring: exponents (i,j) -> Fraction."""
    def __init__(self,v=0):
        if isinstance(v,P):self.t=dict(v.t)
        elif isinstance(v,dict):self.t={k:F(x) for k,x in v.items() if x}
        else:self.t={(0,0):F(v)} if v else {}
    def __add__(self,other):
        o=P(other); d=dict(self.t)
        for k,v in o.t.items():d[k]=d.get(k,F(0))+v
        return P(d)
    __radd__=__add__
    def __neg__(self):return P({k:-v for k,v in self.t.items()})
    def __sub__(self,other):return self+(-P(other))
    def __rsub__(self,other):return P(other)-self
    def __mul__(self,other):
        o=P(other);d={}
        for (i,j),v in self.t.items():
            for (k,l),w in o.t.items():d[(i+k,j+l)]=d.get((i+k,j+l),F(0))+v*w
        return P(d)
    __rmul__=__mul__
    def __truediv__(self,other):return self * (F(1) / F(other))
    def __pow__(self,n):
        assert isinstance(n,int) and n>=0
        t=P(1)
        for _ in range(n):t=t*self
        return t
    def __eq__(self,other):return self.t==P(other).t
    def __repr__(self):return repr(self.t)
Q=P({(1,0):1}); R=P({(0,1):1})

def B(m):return F(2)-F(1,2**(m+1))
def decay(n):return F(1,4*3**n)
def u(w):
    try:m=w.index(2)
    except ValueError:m=len(w)
    return B(m)
def h(w):return u(w)+decay(len(w))
def hbin(m):return B(m)+decay(m)
def xexit(m):return (hbin(m)+2*B(m))/3

def symbolic_audit():
    q,r=Q,R # q = 2^-m, r = 3^-m, independent symbolic indeterminates
    hm=2-q/2+r/4
    Bm=2-q/2
    hnext=2-q/4+r/12
    x=(hm+2*Bm)/3
    assert x==Bm+r/12
    hprev=2-q+3*r/4
    assert hm-hprev==2*(hnext-hm)+(x-hm)
    # After the first 2, only delta changes; three equal child increments.
    delta=r/4
    assert delta-3*delta == 3*(delta/3-delta)
    pure=2*(hnext-hm)**2+(x-hm)**2
    exited=3*(delta/3-delta)**2
    assert pure==q**2/8-q*r/6+r**2/12
    assert exited==r**2/12
    # Counts: 2^n = 1/q pure prefixes; 3^n-2^n = 1/r-1/q exited.
    # Multiply E_n equality by q*r so only polynomial arithmetic remains.
    assert r*pure+(q-r)*exited == q*r*(q/8-r/12)
    # Directed tail is an antiderivative of this level-shell identity.
    tail=q/4-r/8
    tail_next=q/8-r/24
    assert tail-(q/8-r/12)-tail_next==0
    assert 2*(hbin(1)-hbin(0))+(xexit(0)-hbin(0))==0
    Etotal=F(1,8)*2-F(1,12)*F(3,2)
    assert Etotal==F(1,8)
    eigen=(F(2)-hbin(0))/2
    assert eigen==F(1,8)
    return {'energy':Etotal,'eigen':eigen,'h0':hbin(0)}

def binary_U_absolute(w):
    if not w:return F(1)
    n=len(w)
    return F(2)-F(1,2**n) if w[0]==0 else F(1,2**n)
def binary_ternary_projection_pinned(w):
    if not w or w[0]==1:return F(0)
    return hbin(len(w)-1)-hbin(0)
def binary_target_stage(w):return F(1,8)*binary_U_absolute(w)

def truncated_h(w,cut):
    return h(w[:cut]) if len(w)>cut else h(w)

def exact_truncation_cauchy(max_depth):
    # Each truncation has ZERO gradients below its cut.
    for N in range(max_depth+1):
        for M in range(N,max_depth+1):
            sq=F(0)
            for n in range(M):
                for w in product((0,1,2),repeat=n):
                    for j in (0,1,2):
                        child=w+(j,)
                        dN=truncated_h(child,N)-truncated_h(w,N)
                        dM=truncated_h(child,M)-truncated_h(w,M)
                        sq+=(dN-dM)**2
            tail=lambda m:F(1,4*2**m)-F(1,8*3**m)
            assert sq==tail(N)-tail(M),(N,M,sq,tail(N)-tail(M))
    return (max_depth+1)*(max_depth+2)//2

def enumerate_exact(max_depth):
    wc=bc=0
    for n in range(max_depth+1):
        shell=F(0)
        for w in product((0,1,2),repeat=n):
            wc+=1
            assert h(w)-u(w)==decay(n)
            outgoing=sum((h(w+(j,))-h(w) for j in (0,1,2)),F(0))
            incoming=F(0) if n==0 else h(w)-h(w[:-1])
            assert incoming==outgoing,(n,w)
            assert (h(w)-u(w))**2==F(1,16*9**n)
            shell+=sum((h(w+(j,))-h(w))**2 for j in (0,1,2))
        assert shell==F(1,8*2**n)-F(1,12*3**n),(n,shell)
        for w in product((0,1),repeat=n):
            bc+=1
            difference=binary_ternary_projection_pinned(w)-binary_target_stage(w)
            assert difference*difference<=F(1,4**n),(n,w,difference)
    return wc,bc

def main():
    ap=argparse.ArgumentParser();ap.add_argument('--depth',type=int,default=8)
    args=ap.parse_args();assert 0<=args.depth<=9
    r=symbolic_audit()
    wc,bc=enumerate_exact(args.depth)
    nc=exact_truncation_cauchy(args.depth)
    print('P55_R92_EXACT_WORD_MODEL_PASS')
    print('symbolic harmonicity: both word cases and root')
    print('energy shell E_n: (1/8)2^(-n) - (1/12)3^(-n)')
    print('energy tail from N: (1/4)2^(-N) - (1/8)3^(-N)')
    print('total energy:',r['energy'],'eigenvalue:',r['eigen'],'h0:',r['h0'])
    print('exact ternary words checked:',wc,'exact binary words checked:',bc)
    print('exact finite-truncation Cauchy pairs:',nc,'(E(H_N-H_M)=tail(N)-tail(M))')
    print('EPISTEMIC_STATUS: model only, no G526 stage existence or Lean kernel proof')
if __name__=='__main__':main()
