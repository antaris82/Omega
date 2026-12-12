#!/usr/bin/env python3
"""Source-matched historical Lean #print axioms from supplied host logs.
Only explicit nonnegative host runs, no negatives and no guessed proof edges.
"""
from pathlib import Path
import csv,zipfile,hashlib,json,re,sys,os
ROOT=Path(__file__).resolve().parents[3];C=Path(__file__).resolve().parent
E=Path(os.environ.get('CNNA_R218_EVIDENCE_DIR', str(C.parent/'EVIDENCE')))
archived={ (r['path'],r['sha256']) for r in csv.DictReader((ROOT/'PHASE_II/ARCHIV_INDEX.tsv').open(),delimiter='\t') }
DATA=json.loads((C/'R218_ADDITIONAL_HOST_LOG_SOURCES.json').read_text())
DECL={r['declaration']:r for r in csv.DictReader((C/'R218_CONSOLIDATED_SOURCE_DECLARATIONS.tsv').open(),delimiter='\t')}
pat1=re.compile(r"'([A-Za-z_][\w.]*)' depends on axioms: \[([^\]]*)\]")
pat0=re.compile(r"'([A-Za-z_][\w.]*)' does not depend on any axioms")
obs={};metadata={}
for arch,logpath in DATA:
 expected=(C.parent/'EVIDENCE'/arch).relative_to(ROOT).as_posix()
 assert (expected,hashlib.sha256((E/arch).read_bytes()).hexdigest()) in archived, ('historic evidence hash',arch)
 with zipfile.ZipFile(E/arch) as z:
  assert z.testzip() is None
  txt=z.read(logpath).decode()
  found=pat1.findall(txt)+[(n,'') for n in pat0.findall(txt)]
  assert found,(arch,logpath)
  assert len(found)==len(set(n for n,a in found)),(arch,logpath)
  for n,a in found:
   assert n in DECL,(arch,logpath,'missing source declaration',n)
   assert not a or set(a.split(', '))<={'propext','Quot.sound'},(n,a)
   if n in obs:assert obs[n]==a,(n,obs[n],a)
   obs[n]=a
   metadata.setdefault(n,[]).append([arch,logpath,hashlib.sha256((E/arch).read_bytes()).hexdigest()])
old_table=(C/'R218_ALL_AVAILABLE_HOST_AXIOMS.tsv').read_bytes() if '--validate' in sys.argv else None
old_prov=(C/'R218_HOST_AXIOM_PROVENANCE.json').read_bytes() if '--validate' in sys.argv else None
with (C/'R218_ALL_AVAILABLE_HOST_AXIOMS.tsv').open('w',newline='',encoding='utf8') as f:
 w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(['declaration','axioms','source_module','evidence_archives','evidence_kind'])
 for n in sorted(obs):
  w.writerow([n,obs[n],DECL[n]['module'],';'.join(sorted({x[0] for x in metadata[n]})),'SOURCE_MATCHED_REAL_HOST_LOG_PROFILE'])
(C/'R218_HOST_AXIOM_PROVENANCE.json').write_text(json.dumps(metadata,indent=2,sort_keys=True)+'\n')
if old_table is not None:
 assert old_table==(C/'R218_ALL_AVAILABLE_HOST_AXIOMS.tsv').read_bytes()
 assert old_prov==(C/'R218_HOST_AXIOM_PROVENANCE.json').read_bytes()
print('PASS R81-R218 HOST HISTORY:',len(obs),'unique profiles,',len(DATA),'positive log streams,',len(set(a for a,b in DATA)),'archives')
