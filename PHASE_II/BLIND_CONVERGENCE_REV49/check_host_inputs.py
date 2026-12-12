#!/usr/bin/env python3
"""Ensure exported formal graph, binder and theorem types describe the same current project environment."""
import csv,hashlib,pathlib,re,sys,json
R=pathlib.Path(__file__).resolve().parents[2]
OUT=pathlib.Path(sys.argv[1]).resolve()
F=OUT/'formal_extract'
paths=[F/x for x in ['graph.tsv','binders.tsv','defheads.tsv','discharge.tsv']]+[OUT/'theorem_types.tsv',OUT/'environment_export.log',OUT/'rev49_axioms.log']
for p in paths:
    assert p.is_file() and p.stat().st_size>10,('missing actual host evidence',p)
modules={r['module'] for r in csv.DictReader((R/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')}
assert len(modules)==1478
N,T,V={},0,0
theorem_nodes=set()
for line in (F/'graph.tsv').open():
 p=line.rstrip('\n').split('\t')
 if p[0]=='N':
  assert len(p)==5 and p[2] in modules and p[1] not in N; N[p[1]]=p[2]
  if p[3]=='thm':theorem_nodes.add(p[1])
 elif p[0]=='T':assert len(p)==3;T+=1
 elif p[0]=='V':assert len(p)==3;V+=1
 else:raise AssertionError(('bad graph row',line[:130]))
assert N and T and V,('missing graph part',len(N),T,V)
seen=set()
for line in (OUT/'theorem_types.tsv').open():
 p=line.rstrip('\n').split('\t',2)
 assert len(p)==3 and p[1] in modules and p[2] and p[0] not in seen,p[:2]
 seen.add(p[0]);assert p[0] in N,('theorem type not in graph',p[0])
assert len(seen)>18000,('suspiciously small theorem export',len(seen))
assert seen==theorem_nodes,('Missing theorem types or extra graph theorem nodes',len(theorem_nodes-seen),len(seen-theorem_nodes))
# Independent cross-export control: all non-generated declaration binders must have graph nodes.
auto=re.compile(r'\.eq_(?:[0-9]+|def)$')
binder_rows=0;automatic_equation_rows=0; missing_decls=set()
for line in (F/'binders.tsv').open():
 p=line.rstrip('\n').split('\t',9)
 assert len(p)==10,('invalid binder',line[:100])
 binder_rows+=1
 if p[1] in N:assert N[p[1]]==p[2],('binder/graph module mismatch',p[:3])
 elif auto.search(p[1]):automatic_equation_rows+=1
 else:missing_decls.add(p[1])
assert not missing_decls,('Binder declarations lost by graph filter',len(missing_decls),sorted(missing_decls)[:25])
# Rev49C: independent control against the environment export, whose filter is only Lean's Name.isInternal.
# Graph, binder and type exporters share substring filters; a shared false positive (e.g. a theorem named
# `match_gen'`) is invisible to their mutual comparison but not to this one.
generated=re.compile(r'\.(?:eq_(?:[0-9]+|def)|match_[0-9]+(?:_[0-9]+)*|_?proof_[0-9]+)$')
env_thms=set()
for line in (OUT/'environment_export.log').open():
 p=line.rstrip('\n').split('\t')
 if len(p)>=5 and p[0]=='C' and p[2]=='theorem' and p[4]=='false' and not generated.search(p[1]):
  env_thms.add(p[1])
assert len(env_thms)>18000,('environment export theorem rows not parsed',len(env_thms))
lost=env_thms-theorem_nodes
assert not lost,('Non-generated theorems of the environment export missing from graph',len(lost),sorted(lost)[:25])
# Confirm that each new theorem occurs in the current environment, not a staged file.
new=json.loads((pathlib.Path(__file__).parent/'NEW_THEOREM_ANCHORS.json').read_text())
assert {x['name'] for x in new}<=seen,('missing integrated theorem',sorted({x['name'] for x in new}-seen))
from subprocess import run
run([sys.executable,str(pathlib.Path(__file__).parent/'check_axiom_output.py'),str(OUT/'rev49_axioms.log')],check=True)
from check_declaration_identity import run as check_identity
check_identity(OUT)
print('PASS fresh formal export',len(modules),'modules',len(N),'constants',len(seen),'theorems',T,'type edges',V,'value edges',binder_rows,'binder rows',automatic_equation_rows,'excluded auto equation binders',len(env_thms),'environment-export theorems matched')
