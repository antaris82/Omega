#!/usr/bin/env python3
"""Reproduzierbare SOURCE-Projektion des aktuellen R218-Standes. KEIN Kernel-T/V-Export."""
from pathlib import Path
import hashlib, csv, json, collections, re, zipfile, sys
ROOT=Path(__file__).resolve().parents[3]
H=ROOT/'PHASE_II/HAUPTFADEN_HILBERT_R79'
C=Path(__file__).resolve().parent
EVIDENCE=H/'EVIDENCE/R218_HOSTLOGS.zip'
def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()
def write_tsv(name,header,rows):
 with (C/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.writer(f,delimiter='\t',lineterminator='\n');w.writerow(header);w.writerows(rows)
def dump(name,obj): (C/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
reg=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
M={r['module']:r for r in csv.DictReader((ROOT/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')}
assert len(M)==len(reg['modules'])==1556
assert set(M)=={r['m'] for r in reg['modules']}
mods=[]; edges=[]; deps={};external=[]
for m,r in sorted(M.items()):
 p=ROOT/r['source'];assert p.is_file() and sha(p)==r['sha256'],m
 mods.append((m,r['source'],r['scope'],r['sha256']))
 imp=re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b',p.read_text(encoding='utf8'),re.M)
 assert len(imp)==len(set(imp)),m
 assert not set(imp)-set(M)-{'Lean'},(m,set(imp)-set(M)-{'Lean'})
 deps[m]=[n for n in imp if n in M]
 for n in imp:
  if n in M:edges.append((m,n,'PROJECT_SOURCE_IMPORT'))
  else:external.append((m,n,'EXTERNAL_LEAN_IMPORT'))
# Kanten sind aus wirklichen aktuellen Importzeilen, nicht dem R78-Graphen.
write_tsv('R218_ALL_MODULES.tsv',('module','source','scope','sha256'),mods)
write_tsv('R218_ALL_MODULE_IMPORTS.tsv',('importer','imported','evidence_kind'),sorted(edges+external))

def bfs(start,end):
 todo=collections.deque([[start]]);seen={start}
 while todo:
  path=todo.popleft();v=path[-1]
  if v==end:return path
  for n in sorted(deps.get(v,[])):
   if n not in seen:seen.add(n);todo.append(path+[n])
 return None
# No compilation required: transitive import evidence under current source hashes.
START='ConsolidatedR96.P55Closed'
SOURCES=['Rootless_Global.G464HaarSeriesFormWitness','Rootless_Global.G449FiniteHaarEnergyOperator','Rootless_Global.G575HaarBinarySpectralTarget','ConsolidatedR95.P55TernaryLift','ConsolidatedR93.P55StageScale']
paths={name:bfs(START,name) for name in SOURCES}
assert all(paths.values()),paths
for name in SOURCES:
 assert paths[name][0]==START and paths[name][-1]==name
write_tsv('P55_IMPORT_WITNESSES.tsv',('target_module','position','module','evidence_kind'),[(target,i,p,'TRANSITIVE_SOURCE_IMPORT_ONLY') for target,path in paths.items() for i,p in enumerate(path)])

# Index all newer Consolidated modules, strictly SOURCE declaration anchors only.
current=[m for m in sorted(M) if re.fullmatch(r'ConsolidatedR(?:81|82|84|85|87|89|90|93|95|96)\.[A-Za-z_][\w]*',m)]
assert len(current)==10,current
pattern=re.compile(r'^\s*(?:(?:private|protected|noncomputable|unsafe)\s+)*(theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+([A-Za-z_][A-Za-z_0-9\x27.]*)\b')
decl=[];anchors={}
for m in current:
 r=M[m];txt=(ROOT/r['source']).read_text(encoding='utf8'); namespace=[]
 for i,line in enumerate(txt.splitlines(),1):
  s=line.strip()
  if s.startswith('namespace '):namespace.append(s.split()[1]);continue
  if s.startswith('end '):
   what=s.split()[1]
   if namespace and namespace[-1]==what:namespace.pop()
   continue
  mat=pattern.match(line)
  if not mat:continue
  kind,name=mat.groups()
  if name in ('where',):continue
  full='.'.join(namespace+[name]) if namespace else name
  if full in anchors:raise ValueError('duplicate source declaration '+full)
  anchors[full]=(m,i)
  decl.append((full,m,r['source'],r['sha256'],i,kind,'LEXICAL_SOURCE_ANCHOR_NOT_KERNEL_EXPORTED'))
write_tsv('R218_CONSOLIDATED_SOURCE_DECLARATIONS.tsv',('declaration','module','source','source_sha256','line','kind','evidence_kind'),decl)
# No claims about exact T or V edges without a genuine Lean Environment export.
with zipfile.ZipFile(EVIDENCE) as z:
 assert z.testzip() is None
 log=z.read('cnna_r218_delta/axioms.log').decode()
 assert z.read('cnna_r218_delta/validate.log').decode().strip()=='PASS exactly 41 distinct R96C axioms profiles (propext/Quot.sound only)'
 assert '633 jobs' in z.read('cnna_r218_delta/build.log').decode().lower() or '633 jobs' in z.read('cnna_r218_delta/build.log').decode()
 checks=z.read('cnna_r218_delta/SHA256SUMS').decode().splitlines()
 for entry in checks:
  h,n=entry.split('  ',1)
  assert hashlib.sha256(z.read('cnna_r218_delta/'+n.removeprefix('./'))).hexdigest()==h,n
profile=re.compile(r"^'(?P<name>[A-Za-z_][\w.]*)' depends on axioms: \[(?P<axioms>[^\]]*)\]$",re.M)
results=profile.findall(log) + [(n,'') for n in re.findall(r"^'([A-Za-z_][\w.]*)' does not depend on any axioms$",log,re.M)]
assert len(results)==len(set(n for n,_ in results))==41, len(results)
assert all((not a) or set(a.split(', '))<={'propext','Quot.sound'} for n,a in results)
assert 'LocalStar.Rootless.r96E_P55' in dict(results)
assert set(dict(results))<=set(anchors),(sorted(set(dict(results))-set(anchors)))
write_tsv('R218_HOST_VERIFIED_AXIOMS.tsv',('declaration','axioms','evidence_kind','evidence_file'),[(n,a,'HOST_R218_TARGETED_BUILD_AND_AXIOM_AUDIT','EVIDENCE/R218_HOSTLOGS.zip::cnna_r218_delta/axioms.log') for n,a in results])
with (C/'R218_CONSOLIDATED_DECLARATIONS.jsonl').open('w',encoding='utf8') as f:
 for full,m,src,h,line,kind,scope in decl:
  p={'declaration':full,'module':m,'source':src,'source_sha256':h,'line':line,'kind':kind,
     'identity_scope':'SOURCE_LEXICAL_ONLY','kernel_TV_edge_scope':'EXPORTED_SEPARATELY_CURRENT_KERNEL_GRAPH',
     'host_axiom_profile':dict(results).get(full),
     'host_profile_scope':'R218_TARGETED_AUDIT' if full in dict(results) else 'NO_R218_HOST_PROFILE'}
  f.write(json.dumps(p,ensure_ascii=False,sort_keys=True)+'\n')
dump('R218_SOURCE_STATUS.json',{'kind':'CURRENT_SOURCE_AND_HOST_KERNEL_TV',
 'date':'2026-11-23','project_module_count':len(M),'import_edge_count':len(edges),
 'external_import_count':len(external),'consolidated_modules_from_R81':current,
 'source_declaration_count':len(decl),'host_checked_R218_axioms':len(results),
 'source_graph_current':True,'R218_KERNEL_TV_GRAPH_EXPORTED':(H/'CURRENT_KERNEL/graph.tsv').is_file(),
 'CURRENT_KERNEL_TV_GRAPH':'CURRENT_KERNEL/graph.tsv',
 'last_kernel_declaration_graph':'CURRENT_KERNEL/graph.tsv',
 'theorem_target':'LocalStar.Rootless.r96E_P55',
 'p55_import_witness_modules':paths,
 'host_log_sha256':sha(EVIDENCE),
 'CAUTION':'Lexical source declarations and module import closure are distinct from the separate host-exported current kernel T/V graph.'})
print('PASS R218 SOURCE CURRENT',len(M),'modules',len(edges),'project imports',len(decl),'source declarations',len(results),'R218 host profiles')
