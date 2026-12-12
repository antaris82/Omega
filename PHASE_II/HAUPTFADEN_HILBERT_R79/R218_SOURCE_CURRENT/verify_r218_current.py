#!/usr/bin/env python3
"""Fail closed on R218 current source graph and real host evidence, no fabricated Kernel T/V."""
from pathlib import Path
import csv, json, hashlib, re, zipfile, subprocess, sys, os
ROOT=Path(__file__).resolve().parents[3]; H=ROOT/'PHASE_II/HAUPTFADEN_HILBERT_R79'; C=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
def read(n):
 with (C/n).open(newline='',encoding='utf8') as f:return list(csv.DictReader(f,delimiter='\t'))
mods={r['module']:r for r in read('R218_ALL_MODULES.tsv')}
assert len(mods)==1556
registry=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
# R253: R218 is last actual host graph; current candidate inventory is a strict extension.
assert set(mods)<={m['m'] for m in registry['modules']}
fixes=json.loads((ROOT/'PHASE_III/Phase3_0020/WARNING_REMEDIATION.json').read_text())['files']
for m,r in mods.items():
 actual=sha(ROOT/r['source'])
 if r['source'] in fixes:
  fix=fixes[r['source']]
  assert fix['before']==r['sha256'] and fix['after']==actual,m
 else: assert actual==r['sha256'],m
imports=set((r['importer'],r['imported'],r['evidence_kind']) for r in read('R218_ALL_MODULE_IMPORTS.tsv'))
recomputed=set()
for m,r in mods.items():
 text=(ROOT/r['source']).read_text(encoding='utf8')
 for n in re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b',text,re.M):
  assert n in mods or n=='Lean',(m,n)
  recomputed.add((m,n,'PROJECT_SOURCE_IMPORT' if n in mods else 'EXTERNAL_LEAN_IMPORT'))
assert imports==recomputed,('stale current source graph',list(recomputed-imports)[:3],list(imports-recomputed)[:3])
# Every consolidated module from R81 on must be represented, whether or not cited in GRENZEN.
required={m for m in mods if re.match(r'ConsolidatedR(?:81|82|84|85|87|89|90|93|95|96)\.',m)}
status=json.loads((C/'R218_SOURCE_STATUS.json').read_text())
assert set(status['consolidated_modules_from_R81'])==required and len(required)==10
# Fail if a named existing project module is absent from the current import graph.
with (H/'GRENZEN_UND_VORAUSSETZUNGEN.tsv').open(encoding='utf8',newline='') as f: boundaries=list(csv.DictReader(f,delimiter='\t'))
for row in boundaries:
 for m in row['modules'].split('; '):
  m=m.strip()
  assert m in mods,(row['id'],'missing current graph module',m)
p55=next(x for x in boundaries if x['id']=='H-B19')
for needed in ('Rootless_Global.G464HaarSeriesFormWitness','Rootless_Global.G449FiniteHaarEnergyOperator','ConsolidatedR96.P55Closed'):
 assert needed in p55['modules'],('missing H-B19 dependency',needed)
assert p55['status']=='HOST_CHECKED_R218_P55_CLOSED_633_JOBS_41_AXIOMS'
# Validate active R218 host evidence and profile status rather than trusting a PASS string alone.
evidence = Path(os.environ.get('CNNA_R218_EVIDENCE_DIR', str(H/'EVIDENCE')))
archive = evidence/'R218_HOSTLOGS.zip'
assert archive.is_file(), 'R218 historic evidence external: set CNNA_R218_EVIDENCE_DIR after hash-bound restoration'
assert sha(archive)==status['host_log_sha256'], 'R218 evidence hash'
with zipfile.ZipFile(archive) as z:
 assert z.testzip() is None
 lines=z.read('cnna_r218_delta/axioms.log').decode()
 assert z.read('cnna_r218_delta/validate.log').decode().strip().startswith('PASS exactly 41')
 for v in z.read('cnna_r218_delta/SHA256SUMS').decode().splitlines():
  h,n=v.split('  ',1)
  assert hashlib.sha256(z.read('cnna_r218_delta/'+n.removeprefix('./'))).hexdigest()==h
profile=dict(re.findall(r"^'([A-Za-z_][\w.]*)' depends on axioms: \[([^\]]*)\]$",lines,re.M))
profile.update({n:'' for n in re.findall(r"^'([A-Za-z_][\w.]*)' does not depend on any axioms$",lines,re.M)})
assert len(profile)==41 and all((not a) or set(a.split(', '))<={'propext','Quot.sound'} for a in profile.values())
assert 'LocalStar.Rootless.r96E_P55' in profile
obs={r['declaration']:r['axioms'] for r in read('R218_HOST_VERIFIED_AXIOMS.tsv')}
assert obs==profile
source=list(read('R218_CONSOLIDATED_SOURCE_DECLARATIONS.tsv'))
assert len(source)==status['source_declaration_count']
assert set(profile)<=set(r['declaration'] for r in source)
for r in source:
 line=(ROOT/r['source']).read_text().splitlines()[int(r['line'])-1]
 assert re.match(r'^\s*(?:(?:private|protected|noncomputable|unsafe)\s+)*(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+'+re.escape(r['declaration'].split('.')[-1])+r'\b',line),r
assert len({r['declaration'] for r in source})==len(source)
assert status['R218_KERNEL_TV_GRAPH_EXPORTED'] is True
assert (H/'CURRENT_KERNEL/graph.tsv').is_file() and status['CURRENT_KERNEL_TV_GRAPH']=='CURRENT_KERNEL/graph.tsv'
subprocess.run([sys.executable,'-B',str(C/'collect_host_history.py'),'--validate'],check=True)
print('PASS CURRENT-R218 SOURCE & HOST',len(mods),'modules',len(imports),'imports',len(source),'source-decls',len(profile),'host-axioms; KERNEL-T/V EXPORTED')
