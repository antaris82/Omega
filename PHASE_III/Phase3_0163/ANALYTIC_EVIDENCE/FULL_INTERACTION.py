"""Full complement commutator geometry: exact rational radial-cone Gram algebra.
No truncation in the computed commutators. Source-to-scalar bridge is analytic,
not yet kernel checked. Independent finite Dirichlet convergence checks included.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from pathlib import Path
import csv, json, math, sys, zipfile
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt

OUT=Path(__file__).resolve().parent

# Edge (0, child endpoint, 0), radial cone (1, root, arity).
def edge(w):return (0,w,0)
def cone(p,w):return (1,w,p)
def reachable(u,v,p):return v[:len(u)]==u and all(c<p for c in v[len(u):])
@lru_cache(None)
def atom_ip(a,b):
    if a>b:return atom_ip(b,a)
    t,u,p=a;s,v,q=b
    if t==0 and s==0:return F(u==v)
    if t==0:return F(1,q**(len(u)-len(v))) if len(u)>len(v) and reachable(v,u,q) else F(0)
    if len(u)>len(v):return atom_ip_ordered(b,a)
    return atom_ip_ordered(a,b)
def atom_ip_ordered(a,b):
    _,u,p=a;_,v,q=b
    return F(1,p**(len(v)-len(u))*(max(p,q)-1)) if reachable(u,v,p) else F(0)
def vector(terms):
    d={}
    for a,c in terms:d[a]=d.get(a,F(0))+c
    return tuple(sorted((a,c) for a,c in d.items() if c))
@lru_cache(None)
def vip(a,b):
    if a>b:return vip(b,a)
    return sum((c*d*atom_ip(x,y) for x,c in a for y,d in b),F(0))
@lru_cache(None)
def eta(p,u,v):
    assert len(v)>len(u) and reachable(u,v,p)
    terms=[]
    for i in range(len(u),len(v)):
        w=v[:i];c=v[i];weight=F(p-1,p)*F(1,p**(len(v)-i-1))
        for j in range(p):
            c0=weight*(1 if j==c else F(-1,p-1));a=w+(j,)
            terms.extend([(edge(a),c0),(cone(p,a),c0)])
    return vector(terms)
@lru_cache(None)
def profile(p,q,v):return vector([(cone(p,v),F(p-1,p)),(cone(q,v),-F(p-1,p))])
# A cross ID (p,u,q,v) denotes [P_p(u),P_q(v)], p<q, u proper ancestor of v.
@lru_cache(None)
def cross_wedge(a,b):
    p,u=a;q,v=b
    if p>q:
        z=cross_wedge(b,a);return tuple((k,-c) for k,c in z)
    if p<q and len(u)<len(v) and reachable(u,v,p):return (((p,u,q,v),1),)
    return ()
@lru_cache(None)
def cross_vectors(k):
    p,u,q,v=k;return eta(p,u,v),profile(p,q,v)
@lru_cache(None)
def wedge_ip(k,l):
    if k>l:return wedge_ip(l,k)
    a,b=cross_vectors(k);c,d=cross_vectors(l)
    return 2*(vip(a,c)*vip(b,d)-vip(a,d)*vip(b,c))
@lru_cache(None)
def complement_comm(a,b):
    p,u,v=a;q,s,t=b;terms={}
    for x,c in [((p,u),1),((p,v),-1)]:
        for y,d in [((q,s),1),((q,t),-1)]:
            for k,e in cross_wedge(x,y):terms[k]=terms.get(k,0)+c*d*e
    return tuple(sorted((k,c) for k,c in terms.items() if c))
@lru_cache(None)
def comm_ip(a,b):
    if a>b:return comm_ip(b,a)
    return sum((c*d*wedge_ip(k,l) for k,c in a for l,d in b),F(0))
def exact_norm(a,b):
    z=complement_comm(a,b);return comm_ip(z,z)
def lam(p,q,k):return F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))
def e(p,q):return F((p-1)*(q-p),p*p*(q-1))

# Exact source-formula consistency: norm, cross pair and full commutator norm.
checks=0
for p in range(2,9):
 for q in range(p+1,13):
  for k in range(1,9):
   v=tuple(i%p for i in range(k));a=eta(p,(),v);b=profile(p,q,v);L=sum((F(1,p**(2*i)) for i in range(k)),F(0));l=lam(p,q,k)
   assert vip(a,a)==L and vip(b,b)==e(p,q) and vip(a,b)==l
   assert wedge_ip((p,(),q,v),(p,(),q,v))==2*l*(1-l)
   assert exact_norm((p,(),v),(q,(),v))==2*l*(1-l)
   checks+=1

# Verify the profile gradient from the actual R248C lift potential, for all
# selected/exited paths in bounded windows, not from its assumed cone norm.
def cone_value(a,w):
    t,u,p=a
    if t==0:return F(w==u)
    return F(1,p**(len(w)-len(u))) if len(w)>len(u) and reachable(u,w,p) else F(0)
def vgrad(x,w):return sum((c*cone_value(a,w) for a,c in x),F(0))
def scan(p,w):
    for i,c in enumerate(w):
        if c>=p:return i
    return len(w)
def profile_potential(p,q,w):
    # r248C_stage_pure/exit: constant D and D(1+kappa)=1/p.
    return F(1,p)*(1-F(1,p**scan(p,w)))+F(p-1,p*(q-1))*F(1,q**len(w))
profile_checks=0
for p in range(2,5):
 for q in range(p+1,7):
  for n in range(1,5):
   for w in product(range(q),repeat=n):
    assert vgrad(profile(p,q,()),w)==profile_potential(p,q,w)-profile_potential(p,q,w[:-1]);profile_checks+=1

family=[]
for p in range(2,6):
 for c in range(p):family.append((p,(),(c,)))
 for k in (2,3):family.append((p,(),(0,)*k))
 for a in (0,1):
  for c in (0,1):family.append((p,(a,),(a,c)))
labels=[f'{p}: {"".join(map(str,u)) or "o"}→{"".join(map(str,v))}' for p,u,v in family];n=len(family)
C=[[complement_comm(a,b) for b in family] for a in family]
W=[[comm_ip(x,x) for x in row] for row in C]
G=[[sum((comm_ip(C[i][k],C[j][k]) for k in range(n)),F(0)) for j in range(n)] for i in range(n)]
for i in range(n):
 assert W[i][i]==0 and G[i][i]==sum(W[i],F(0))
 for j in range(n):
  assert W[i][j]>=0 and W[i][j]==W[j][i] and G[i][j]==G[j][i]
  if family[i][0]==family[j][0]:assert W[i][j]==0
  assert G[i][i]+G[j][j]-2*G[i][j]>=0
with (OUT/'full_interaction.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['left','right','commutator_HS_squared_exact','interaction_signature_gram_exact','interaction_signature_distance_squared_exact','nonzero_cross_terms_after_cancellation'])
 for i in range(n):
  for j in range(i,n):w.writerow([labels[i],labels[j],str(W[i][j]),str(G[i][j]),str(G[i][i]+G[j][j]-2*G[i][j]),len(C[i][j])])
A=np.array(G,float);J=np.eye(n)-np.ones((n,n))/n;vals,vecs=np.linalg.eigh(J@A@J);order=np.argsort(vals)[::-1];vals=vals[order];vecs=vecs[:,order];X=vecs[:,:2]*np.sqrt(np.maximum(vals[:2],0));D=np.sqrt(np.maximum(0,np.diag(A)[:,None]+np.diag(A)[None,:]-2*A));D2=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=2);stress=float(np.sqrt(np.sum((D-D2)**2)/np.sum(D**2)));

def rational_rank(rows):
 M=[list(r) for r in rows];r=0
 for j in range(len(M[0])):
  k=next((k for k in range(r,len(M)) if M[k][j]),None)
  if k is None:continue
  M[r],M[k]=M[k],M[r];pivot=M[r][j];M[r]=[x/pivot for x in M[r]]
  for i in range(r+1,len(M)):
   c=M[i][j]
   if c:M[i]=[x-c*y for x,y in zip(M[i],M[r])]
  r+=1
  if r==len(M):break
 return r
exact_rank=rational_rank(G);centered_rank=rational_rank([[G[i][j]-G[i][0]-G[0][j]+G[0][0] for j in range(1,n)] for i in range(1,n)]);print("Exact ranks",exact_rank,centered_rank,flush=True)
Wf=np.sqrt(np.array(W,float))
fig,ax=plt.subplots(figsize=(11,9));im=ax.imshow(Wf,cmap='magma',vmin=0);ax.set_title('Full commutator coupling | exact infinite tails');ax.set_xticks(range(n),labels,rotation=90,fontsize=7);ax.set_yticks(range(n),labels,fontsize=7);fig.colorbar(im,ax=ax,label='Hilbert–Schmidt norm of [D, E]',shrink=.8);fig.tight_layout();fig.savefig(OUT/'global_coupling.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,7));
for p in range(2,6):
 ix=[i for i,f in enumerate(family) if f[0]==p];ax.scatter(X[ix,0],X[ix,1],label=f'p={p}');
 for i in ix:
  if family[i][1]==():ax.annotate(labels[i],X[i],fontsize=7,xytext=(4,4),textcoords='offset points')
ax.set_title(f'Full interaction signature geometry | 38 reference complements\nExact centered rank {centered_rank}; 2D stress {stress:.3f}');ax.legend();ax.set_aspect('equal');ax.set_xlabel('MDS 1');ax.set_ylabel('MDS 2');fig.tight_layout();fig.savefig(OUT/'global_interaction_embedding.png',dpi=180);plt.close(fig)

# Independent finite tree Dirichlet solver: uses existing project implementation
# if a baseline archive is supplied; exact elimination, then numerical QR.
def load_solver(path):
 with zipfile.ZipFile(path) as z:
  name=next(s for s in z.namelist() if s.endswith('/R228_IndependentDirichlet.py'))
  ns={'__name__':'independent_baseline'};exec(compile(z.read(name),name,'exec'),ns);return ns['project']
finite=[]
if len(sys.argv)>1:
 project=load_solver(sys.argv[1]);tests=[((2,(),(0,)),(3,(),(0,))),((2,(),(1,)),(3,(),(0,0))),((2,(),(0,)),(3,(),(0,0))),((2,(0,),(0,1)),(3,(),(0,))),((2,(),(0,0)),(3,(0,),(0,1))),((2,(),(0,)),(3,(),(2,)))]
 for H in (3,4,5):
  edges=[w for k in range(1,H+1) for w in product(range(3),repeat=k)];m=len(edges)
  @lru_cache(None)
  def proj(p,u):
   N=H-len(u);leaves=list(product(range(p),repeat=N));cols=[]
   for t in leaves[:-1]:
    U=project(p,N,u,lambda w,t=t:F(w==u+t));cols.append([float(U(w)-U(w[:-1])) for w in edges])
   Q,_=np.linalg.qr(np.array(cols).T,mode='reduced');return Q@Q.T
  @lru_cache(None)
  def comp(a):
   p,u,v=a;return proj(p,u)-proj(p,v)
  for a,b in tests:
   x,y=comp(a),comp(b);assert np.linalg.norm(x@x-x)<1e-8 and np.linalg.norm(y@y-y)<1e-8
   K=x@y-y@x;val=float(np.sum(K*K));target=float(exact_norm(a,b));finite.append({'H':H,'a':str(a),'b':str(b),'finite_HS_squared':val,'full_exact':str(exact_norm(a,b)),'absolute_error':abs(val-target)})
 for j in range(len(tests)):
  errors=[finite[i*len(tests)+j]['absolute_error'] for i in range(3)]
  assert errors[-1]<=errors[0]+1e-10,(tests[j],errors)

summary={'source_consistency_cases':checks,'profile_edge_checks':profile_checks,'family_size':n,'unordered_pairs':n*(n-1)//2,'nonzero_pairs':sum(W[i][j]>0 for i in range(n) for j in range(i+1,n)),'nonzero_pairs_with_multiple_cross_terms':sum(W[i][j]>0 and len(C[i][j])>1 for i in range(n) for j in range(i+1,n)),'max_cross_terms':max(len(x) for row in C for x in row),'exact_gram_rank':exact_rank,'exact_centered_rank':centered_rank,'zero_distance_pairs':sum(G[i][i]+G[j][j]-2*G[i][j]==0 for i in range(n) for j in range(i+1,n)),'two_dimensional_variance_fraction':float(sum(vals[:2])/sum(vals)),'two_dimensional_distance_stress':stress,'maximum_HS_squared_exact':str(max(max(row) for row in W)),'minimum_positive_HS_squared_exact':str(min(x for row in W for x in row if x)),'finite_dirichlet_checks':finite,'status':'Analytic full-tail reconstruction; exact rational scalar calculations; finite Dirichlet projection check floating-point after exact harmonic elimination. No Lean execution.'}
(OUT/'full_results.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
