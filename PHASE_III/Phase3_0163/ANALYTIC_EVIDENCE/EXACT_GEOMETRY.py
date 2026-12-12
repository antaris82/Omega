"""Finite block overlap geometry and full same-path commutator invariants.
No external data. Fraction arithmetic for overlap and coupling invariants.
The finite block projectors contain full infinite harmonic tails, not cut edges.
"""
from fractions import Fraction as F
from itertools import product
from functools import lru_cache
from collections import Counter
from pathlib import Path
import csv, json, math
import numpy as np
import matplotlib
matplotlib.use('Agg')
import matplotlib.pyplot as plt
OUT=Path(__file__).resolve().parent

@lru_cache(None)
def blocks(p,u,v,H):
    assert v[:len(u)]==u and len(v)>len(u) and max(v[len(u):])<p
    return frozenset(u+w for k in range(max(0,H-len(u))) for w in product(range(p),repeat=k) if (u+w)[:len(v)]!=v)

def rank(p,S): return (p-1)*len(S)

def block_trace_equal_root(p,q):
    assert p<=q
    return F((p-1)**2*q,p*(q-1))

def block_trace_descendant(p,q,k):
    assert p<=q and k>0
    return F((p-1)**2*(q-p),p*(q-1)*p**(2*k))

def trace_overlap(p,S,q,T):
    if p>q: return trace_overlap(q,T,p,S)
    result=len(S&T)*block_trace_equal_root(p,q)
    if p==q: return result
    counts=Counter()
    for y in T:
        for k in range(1,len(y)+1):
            if y[-k]>=p: break
            if y[:-k] in S: counts[k]+=1
    return result+sum((n*block_trace_descendant(p,q,k) for k,n in counts.items()),F(0))

def lam(p,q,k):
    assert 2<=p<q and k>=1
    return F(q-p,(p+1)*(q-1))*(1-F(1,p**(2*k)))

def e(p,q):return F((p-1)*(q-p),p*p*(q-1))

# Independent cross-block pairing check: sum primitive gradients on explicit edges.
def amp(p,j): return tuple(F(int(i==j)-int(i==p-1)) for i in range(p))
def grad(p,u,a,H):
    return {u+w+(c,): F(p-1,p)*a[(w+(c,))[0]]/p**k for k in range(H-len(u)) for w in product(range(p),repeat=k) for c in range(p)}
def ip(g,h):return sum((a*h.get(w,0) for w,a in g.items()),F(0))
def exact_cross_pair(p,u,a,q,v,b):
    if u==v:
        m=min(p,q)
        return F(p-1,p)*F(q-1,q)*sum((a[c]*b[c] for c in range(m)),F(0))/(1-F(m,p*q))
    if len(u)>len(v):return exact_cross_pair(q,v,b,p,u,a)
    if v[:len(u)]!=u or any(i>=p for i in v[len(u):]):return F(0)
    m=min(p,q); k=len(v)-len(u)
    return F(p-1,p)*F(q-1,q)*a[v[len(u)]]*sum(b[:m],F(0))*F(1,p**k)/(1-F(m,p*q))
def mm(A,B):return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def tr(A):return sum((A[i][i] for i in range(len(A))),F(0))
def invgram(p):return [[F(p,p-1)*(int(i==j)-F(1,p)) for j in range(p-1)] for i in range(p-1)]
def transpose(A):return list(map(list,zip(*A)))
checks=Counter()
for p in range(2,5):
 for q in range(p,6):
  for u,v in [((),()),((),(0,)),((),(1,0)),((),(q-1,)),((0,),(1,)),((0,),())]:
   H=max(len(u),len(v))+4
   C=[]
   for i in range(p-1):
    row=[]
    for j in range(q-1):
     a,b=amp(p,i),amp(q,j); c=exact_cross_pair(p,u,a,q,v,b)
     got=ip(grad(p,u,a,H),grad(q,v,b,H))
     # All shared edge levels are a geometric sequence of ratio min(p,q)/(pq).
     assert got==c*(1-F(min(p,q),p*q)**(H-max(len(u),len(v))))
     row.append(c);checks['explicit_edge_pairings']+=1
    C.append(row)
   val=tr(mm(mm(mm(invgram(p),C),invgram(q)),transpose(C)))
   if u==v:expected=block_trace_equal_root(p,q)
   elif len(u)<len(v) and v[:len(u)]==u and all(i<p for i in v[len(u):]):expected=block_trace_descendant(p,q,len(v)-len(u))
   else:expected=F(0)
   assert val==expected;checks['block_trace_matrix_checks']+=1

# Cross-check trace overlaps against block-by-block Gram matrix multiplication.
for p,q in [(2,2),(2,3),(2,4),(3,4)]:
 for u,v,s,t in [((),(0,),(),(1,)),((),(0,),(1,),(1,0)),((0,),(0,1),(),(0,)),((),(0,0),(),(0,1))]:
  A=blocks(p,u,v,3);B=blocks(q,s,t,3);got=F(0)
  for x in A:
   for y in B:
    C=[[exact_cross_pair(p,x,amp(p,i),q,y,amp(q,j)) for j in range(q-1)] for i in range(p-1)]
    got+=tr(mm(mm(mm(invgram(p),C),invgram(q)),transpose(C)))
  assert got==trace_overlap(p,A,q,B);checks['complete_projector_trace_checks']+=1

# Reconstruct the R249 ancestor eigenvalue from the full tail of the block overlap.
for p in range(2,10):
 for q in range(p+1,13):
  for k in range(1,13):
   # For an ancestor block at distance j, all its q-block overlaps below v sum to
   # block_trace_descendant(j) * sum(p^n p^(-2n)) = block_trace_descendant(j)*p/(p-1).
   got=sum((block_trace_descendant(p,q,j)*F(p,p-1) for j in range(1,k+1)),F(0))
   assert got==lam(p,q,k);checks['R249_lambda_reconstructions']+=1

# Families: fixed local reference, actual arities 2..5, all first children, and
# deeper cuts along the 0 path; additional translated descendants within the window.
family=[]
for p in range(2,6):
 for c in range(p):family.append((p,(),(c,)))
 for k in (2,3):family.append((p,(),(0,)*k))
 for a in (0,1):
  for c in (0,1):family.append((p,(a,),(a,c)))
labels=[f'{p}: {"".join(map(str,u)) or "o"}→{"".join(map(str,v))}' for p,u,v in family]
results={}; gram_data={}
for H in (3,4,5):
 S=[blocks(p,u,v,H) for p,u,v in family];r=[rank(p,T) for (p,_,_),T in zip(family,S)];m=len(r)
 K=np.eye(m);rows=[]
 for i in range(m):
  for j in range(i,m):
   p,q=family[i][0],family[j][0];t=trace_overlap(p,S[i],q,S[j]);assert 0<=t<=min(r[i],r[j]);checks['family_trace_bounds']+=1
   val=float(t)/math.sqrt(r[i]*r[j]);K[i,j]=K[j,i]=val
   if i==j:assert t==r[i]
   rows.append([labels[i],labels[j],r[i],r[j],str(t),val,2-2*val])
 with (OUT/f'overlap_H{H}.csv').open('w',newline='') as f:
  w=csv.writer(f);w.writerow(['left','right','rank_left','rank_right','trace_exact','normalized_overlap','distance_squared']);w.writerows(rows)
 eig=np.linalg.eigvalsh(K); assert eig[0]>-1e-10
 J=np.eye(m)-np.ones((m,m))/m;C=J@K@J;vals,vecs=np.linalg.eigh(C);order=np.argsort(vals)[::-1];vals=vals[order];vecs=vecs[:,order];X=vecs[:,:2]*np.sqrt(np.maximum(vals[:2],0))
 distances=np.sqrt(np.maximum(0,2-2*K));dist2=np.linalg.norm(X[:,None,:]-X[None,:,:],axis=2);stress=float(np.sqrt(np.sum((distances-dist2)**2)/np.sum(distances**2)))
 pairvals=[K[i,j] for i in range(m) for j in range(i+1,m) if family[i][0]!=family[j][0]]
 results[str(H)]={'family_size':m,'rank_range':[min(r),max(r)],'gram_min_eigenvalue':float(eig[0]),'centered_embedding_rank_tol_1e-9':int(sum(vals>1e-9)),'first_two_variance_fraction':float(sum(vals[:2])/sum(vals)),'2d_distance_stress':stress,'mixed_mean':float(np.mean(pairvals)),'mixed_max':float(max(pairvals)),'example_p2_p4_same_edge':float(K[family.index((2,(),(0,))),family.index((4,(),(0,)))])}
 gram_data[H]=(K,X)

# Exact full commutator invariants; no finite horizon.
with (OUT/'same_path_full_commutator.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['p','q','path_length','lambda_exact','operator_norm_squared_exact','HS_norm_squared_exact','principal_angle_degrees'])
 for p in range(2,9):
  for q in range(p+1,13):
   for k in range(1,13):
    l=lam(p,q,k);c=l*(1-l);w.writerow([p,q,k,str(l),str(c),str(2*c),math.degrees(math.acos(math.sqrt(float(l))))])

fig,ax=plt.subplots(figsize=(11,9));K,X=gram_data[5];im=ax.imshow(K,vmin=0,vmax=1,cmap='viridis');ax.set_title('Finite complement projector overlap | H = 5 | 38 operators');ax.set_xticks(range(len(labels)),labels,rotation=90,fontsize=7);ax.set_yticks(range(len(labels)),labels,fontsize=7);fig.colorbar(im,ax=ax,label='Tr(D E) / sqrt(rank D rank E)',shrink=.8);fig.tight_layout();fig.savefig(OUT/'overlap_H5.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(10,7));
for p in range(2,6):
 ix=[i for i,f in enumerate(family) if f[0]==p];ax.scatter(X[ix,0],X[ix,1],label=f'p={p}');
 for i in ix:
  if family[i][1]==():ax.annotate(labels[i],X[i],fontsize=7,xytext=(4,4),textcoords='offset points')
ax.set_title(f'Classical MDS of finite overlap geometry (H=5)\n2D distance stress = {results["5"]["2d_distance_stress"]:.3f}; not a faithful global embedding');ax.legend();ax.set_aspect('equal');ax.set_xlabel('MDS 1');ax.set_ylabel('MDS 2');fig.tight_layout();fig.savefig(OUT/'embedding_H5.png',dpi=180);plt.close(fig)
fig,ax=plt.subplots(figsize=(9,5));
for p,q in [(2,3),(2,4),(2,8),(3,4),(4,8),(6,12)]:
 ax.plot(range(1,13),[math.sqrt(float(lam(p,q,k)*(1-lam(p,q,k)))) for k in range(1,13)],'o-',label=f'{p} → {q}')
ax.set_title('Full same-path complement commutator | no truncation');ax.set_xlabel('Path length k');ax.set_ylabel('Operator norm');ax.legend(ncol=2);fig.tight_layout();fig.savefig(OUT/'full_commutator.png',dpi=180);plt.close(fig)
summary={'checks':dict(checks),'finite_geometry':results,'note':'Exact rational traces in finite block approximation; eigenspectra and MDS floating-point. Full commutator formula analytic, Lean candidate unbuilt.'}
(OUT/'results.json').write_text(json.dumps(summary,indent=2)+'\n');print(json.dumps(summary,indent=2))
