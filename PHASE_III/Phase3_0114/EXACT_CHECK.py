#!/usr/bin/env python3
"""Independent exact rational comparisons. No Lean execution or probability premise."""
from fractions import Fraction as Q
from collections import Counter
from itertools import product
import sympy as sp
checks=Counter()
def ck(k,x):
    assert x,k
    checks[k]+=1
def mat(x):return sp.Matrix(x)
def tr(x):return sp.trace(x)
I=sp.eye(3)
# A rank-one seed is recovered from the commutator of two rank-one projectors.
for a in range(1,12):
    t=sp.Rational(a,13);c=(1-t*t)/(1+t*t);s=2*t/(1+t*t)
    u=mat([1,0,0]);v=mat([c,s,0]);P=u*u.T;V=v*v.T;C=P*V-V*P;lam=c*c;F=sp.diag(1,1,0)
    ck('rank-seed plane',C.T*C==lam*(1-lam)*F)
    ck('rank-seed line',F*P==P and P.rank()==1)
    ck('matrix units from seed',P*V*(I-P)/(c*s)==mat([[0,1,0],[0,0,0],[0,0,0]]))
# Orthogonal compression: exact state split, trace, purity, spectrum and variance.
E=sp.diag(1,1,0)
for i,j in product(range(-4,5),repeat=2):
    t=sp.Rational(i,5);s=sp.Rational(j,5);d=1+t*t+s*s
    u=mat([(1-t*t-s*s)/d,2*t/d,2*s/d]);rho=u*u.T;v=E*u;l=1-(v.T*v)[0];r=1-l
    eff=(v*v.T+sp.diag(0,0,l))
    ck('global purity',tr(rho)==1 and rho*rho==rho)
    ck('effective trace',tr(eff)==1)
    ck('effective purity',tr(eff*eff)==r*r+l*l)
    ck('linear entropy',1-tr(eff*eff)==2*r*l and 0<=2*r*l<=2*l)
    for k in range(-2,3):
        A=mat([[k,1,0],[1,-k,0],[0,0,2*k+1]])
        z=(u.T*A*u)[0];w=A*u-z*u
        ck('state read',tr(rho*A)==tr(eff*A))
        ck('state split',z==(v.T*A*v)[0]+l*(2*k+1))
        ck('variance',tr(rho*A.T*A)-z*z==(w.T*w)[0] and (w.T*w)[0]>=0)
# Equal coarse states can evolve to different coarse states without any global mixture.
P=sp.diag(1,0);a,b=sp.Rational(3,5),sp.Rational(4,5);u=mat([a,b]);v=mat([a,-b]);U=mat([[a,b],[-b,a]])
ck('equal restriction',sp.diag(*(u*u.T).diagonal())==sp.diag(*(v*v.T).diagonal()))
ck('nonautonomous restriction',tr(P*U*u*u.T*U.T)!=tr(P*U*v*v.T*U.T))
ck('unitary defect',sp.eye(2)==U.T*U)
K=P*U*P;L=(sp.eye(2)-P)*U*P
ck('compression defect',P-K.T*K==L.T*L)
# Symbolic certificate for the sharper uniform leakage envelope of Phase 3.0113.
x=sp.symbols('x');N=1-16*x*x+32*x**3;k=3-12*x+16*x*x
ck('sharp envelope factorization',sp.expand(9*N-k*k)==72*x-384*x*x+672*x**3-256*x**4)
# On 0<=x<=1/16: N>=15/16; 72-384/16-256/16^3>0.
ck('positive envelope witness',Q(72)-Q(384,16)-Q(256,16**3)>0 and 1-Q(16,16**2)>0)
# Check all scalar readout prefixes separately; this does not execute the Lean certificates.
h=sp.symbols('h');A=lambda a,b,m:(a,-b,2*h*a-m);B=lambda a,b,m:(-a,b,2*h*b-m);M=lambda a,b,m:(2*h*m-a,2*h*m-b,m)
alpha=2*h*(1-2*h*h);gamma=(1-4*h*h)**2
G=mat([[1,0,h],[0,1,h],[h,h,1]]);v=mat([alpha,alpha,gamma]);r0=tuple(sp.expand(y) for y in G*v)
ck('axis initial read',r0==(3*h-12*h**3+16*h**5,3*h-12*h**3+16*h**5,1-4*h*h+8*h**4))
# SymPy expands and orders terms; use polynomial equality rather than string ordering.
r=r0
for letter in 'MBMBMAMABMBMAMAM':
    r=tuple(sp.expand(y) for y in {'A':A,'B':B,'M':M}[letter](*r))
ck('axis fixed read',all(sp.expand(a-b)==0 for a,b in zip(r,r0)))
ck('axis norm',sp.expand((v.T*G*v)[0]-(1-16*h**4+32*h**6))==0)
for p in range(2,8):
    for depth in range(2,9):
        h0=Q(1,p**depth);delta=2*h0*h0*(3-12*h0*h0+16*h0**4)**2/(1-16*h0**4+32*h0**6)
        ell=min(Q(1),4*delta)
        ck('sharp uniform bound sample',ell<=72*h0*h0)
        ck('purity envelope sample',2*ell*(1-ell)<=144*h0*h0)
print('PASS',sum(checks.values()),dict(checks))
