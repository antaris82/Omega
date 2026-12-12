#!/usr/bin/env python3
import csv,hashlib,sys
from pathlib import Path
from plan_incremental import inventory,clean_hashes,sha
R=Path(__file__).resolve().parents[2]
p=R/'PHASE_III/Phase3_0158/SharedRecordBankShadow.lean'
assert sha(p)=='571f81d9a9ace1de2a1ec6c6e2f6e7eaecf1a7c9d1f0572c56de6c81eea8998b'
s=p.read_text();assert s.count('end LocalStar.Rootless')==1
p.write_text(s.replace('end LocalStar.Rootless','theorem ff_bank_converter_coefficients (o : N) (w : W) :\n    B o (e o w) (p3cvA o w (e o w)) = C n3 n4 ∧\n    B o (e o w) (p3cvB o w (e o w)) = C n1 n2 ∧\n    B o (p3cvB o w (e o w)) (p3cvA o w (e o w)) = C n5 n12 :=\n    ⟨alpha o w,beta o w,gamma o w⟩\n\n'+ 'end LocalStar.Rootless')+'\n#print axioms LocalStar.Rootless.ff_bank_converter_coefficients\n')
assert sha(p)=='0d787db67242aa0c50c5f1f70f91f62e28ee3f31611d039937760bc4d55c6d61'
idx=p.parent/'CANDIDATE_INDEX.tsv'
with idx.open() as f: rows=list(csv.DictReader(f,delimiter='\t'))
for r in rows:
 if r['file']==p.name:r['sha256']=sha(p)
line=next(i for i,s in enumerate(p.read_text().splitlines(),1) if s.startswith('theorem ff_bank_converter_coefficients '))
rows.append(dict(file=p.name,line=line,declaration='LocalStar.Rootless.ff_bank_converter_coefficients',status='kandidat',sha256=sha(p)))
with idx.open('w') as f:
 w=csv.DictWriter(f,fieldnames=list(rows[0]),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
_,_,mods=inventory(R)
with (R/'tools/export/PROJECT_MODULES.tsv').open('w') as f:
 w=csv.DictWriter(f,fieldnames=['module','source','scope','sha256'],delimiter='\t',lineterminator='\n');w.writeheader()
 for m,v in sorted(mods.items()):w.writerow({'module':m,**{k:v[k] for k in ('source','scope','sha256')}})
manifest=R/'CLEAN_MANIFEST.tsv';exclude={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
manifest.write_text('path\tsha256\n'+''.join(f'{q.relative_to(R).as_posix()}\t{sha(q)}\n' for q in sorted(R.rglob('*')) if q.is_file() and q!=manifest and not exclude.intersection(q.relative_to(R).parts)))
clean_hashes(R)
print('Prepared one additive bank coefficient export; separate affected-module host audit required.')
