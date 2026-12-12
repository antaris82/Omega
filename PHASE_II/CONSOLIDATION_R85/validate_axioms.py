#!/usr/bin/env python3
import sys,re
text=open(sys.argv[1]).read()
names=['r85D_sqrt_mono','r85D_sqrt_mul','r85D_absR_square','r85D_sqrt_square_absR','r85D_energyNorm_nonneg','r85D_energyNorm_square','r85D_energyNorm_zero_iff','r85D_energyNorm_scale','r85D_addSquare','r85D_pair_le_norm_mul','r85D_energyNorm_triangle']
pat=re.compile(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]")
rows=pat.findall(text)
assert len(rows)==len(names),('count mismatch',len(rows),len(names))
assert [n for n,_ in rows]==names,'wrong or missing theorem names'
for n,ax in rows:
 a=[v.strip() for v in ax.split(',') if v.strip()]
 assert set(a)<= {'propext','Quot.sound'},(n,a)
assert not any(x in text for x in ('sorryAx','Classical.choice','error:','Error:')), 'forbidden or error'
print('PASS exactly 11 R85 axiom profiles')
