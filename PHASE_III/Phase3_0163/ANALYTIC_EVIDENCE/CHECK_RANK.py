"""Exact rank of the full commutator using at most two grouped wedges."""
from pathlib import Path
import json, csv
from collections import Counter
from fractions import Fraction as F
OUT=Path(__file__).resolve().parent
# Load only the mathematical definitions, not the numerical experiment driver.
source=(OUT/'FULL_INTERACTION.py').read_text().split('# Exact source-formula consistency:')[0]
exec(compile(source,'FULL_INTERACTION.py:definitions','exec'),globals())
def rank_exact(M):
    M=[list(r) for r in M];r=0
    if not M:return 0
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
def multiply(A,B):return [[sum((x*y for x,y in zip(row,col)),F(0)) for col in zip(*B)] for row in A]
def group(C):
    d={}
    for (p,u,q,v),sign in C:
        key=(p,q,v);d.setdefault(key,[]).extend((a,sign*c) for a,c in eta(p,u,v))
    return [(vector(terms),profile(*key)) for key,terms in d.items() if vector(terms)]
def op_rank(C):
    groups=group(C);assert len(groups)<=2
    if not groups:return 0
    V=[v for pair in groups for v in pair];G=[[vip(x,y) for y in V] for x in V];m=len(V)
    J=[[F(0) for _ in V] for _ in V]
    for i in range(0,m,2):J[i][i+1]=F(1);J[i+1][i]=F(-1)
    return rank_exact(multiply(multiply(G,J),G))
family=[]
for p in range(2,6):
    for c in range(p):family.append((p,(),(c,)))
    for k in (2,3):family.append((p,(),(0,)*k))
    for a in (0,1):
        for c in (0,1):family.append((p,(a,),(a,c)))
def label(a):
    p,u,v=a;return f'{p}: {"".join(map(str,u)) or "o"}→{"".join(map(str,v))}'
counts=Counter();examples={}
with (OUT/'commutator_ranks.csv').open('w',newline='') as f:
    w=csv.writer(f);w.writerow(['left','right','exact_rank'])
    for i,a in enumerate(family):
        for b in family[i+1:]:
            c=complement_comm(a,b);r=op_rank(c);assert r in (0,2,4);assert (r==0)==(comm_ip(c,c)==0);counts[r]+=1
            examples.setdefault(r,[label(a),label(b),str(comm_ip(c,c))]);w.writerow([label(a),label(b),r])
# Countercheck for the finite reference-bank degeneracy.
a=(2,(1,),(1,0));b=(2,(1,),(1,1));extra=(3,(1,),(1,0,0));A=complement_comm(a,extra);B=complement_comm(b,extra);delta=comm_ip(A,A)+comm_ip(B,B)-2*comm_ip(A,B)
assert delta>0
out={'rank_distribution':dict(counts),'examples':examples,'degenerate_bank_pair':[label(a),label(b)],'extra_reference':label(extra),'new_signature_distance_squared_exact':str(delta)}
(OUT/'rank_results.json').write_text(json.dumps(out,indent=2)+'\n');print(json.dumps(out,indent=2))
