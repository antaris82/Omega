"""Finite exact lower bounds for the proposed all-complement supremum metric."""
from pathlib import Path
from fractions import Fraction as F
import csv,json
OUT=Path(__file__).resolve().parent
exec(compile((OUT/'FULL_INTERACTION.py').read_text().split('# Exact source-formula consistency:')[0],'FULL_INTERACTION.py:definitions','exec'),globals())
family=[]
for p in range(2,6):
 for c in range(p):family.append((p,(),(c,)))
 for k in (2,3):family.append((p,(),(0,)*k))
 for a in (0,1):
  for c in (0,1):family.append((p,(a,),(a,c)))
def label(a):
 p,u,v=a;return f'{p}: {"".join(map(str,u)) or "o"}→{"".join(map(str,v))}'
extra=(3,(1,),(1,0,0));bank=family+[extra]
C=[[complement_comm(a,b) for b in bank] for a in family];n=len(family)
values=[]
with (OUT/'supremum_metric_lower_bounds.csv').open('w',newline='') as f:
 w=csv.writer(f);w.writerow(['left','right','max_squared_original_38','max_squared_extended_39','maximizing_reference'])
 for i in range(n):
  for j in range(i+1,n):
   v=[comm_ip(a,a)+comm_ip(b,b)-2*comm_ip(a,b) for a,b in zip(C[i],C[j])]
   assert min(v)>=0
   k=max(range(len(v)),key=v.__getitem__);v0=max(v[:-1]);v1=v[k]
   assert v1>0
   values.append((v0,v1));w.writerow([label(family[i]),label(family[j]),str(v0),str(v1),label(bank[k])])
result={'target_pairs':len(values),'reference_bank_size':len(bank),'unseparated_original_bank':sum(a==0 for a,b in values),'unseparated_extended_bank':sum(b==0 for a,b in values),'minimum_positive_squared_lower_bound_extended':str(min(b for a,b in values)),'maximum_squared_lower_bound_extended':str(max(b for a,b in values)),'strictly_improved_pairs':sum(b>a for a,b in values),'status':'Exact finite lower bounds only; no supremum attainment or exact global value claim.'}
(OUT/'supremum_results.json').write_text(json.dumps(result,indent=2)+'\n');print(json.dumps(result,indent=2))
