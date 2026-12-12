#!/usr/bin/env python3
"""Validate compact recovery evidence, without asserting a canonical release or a green candidate run."""
from pathlib import Path
import csv,json,hashlib,collections,re,sys
from verify_current_snapshot import check_candidate_index
R=Path(__file__).resolve().parents[1]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
load=lambda p:json.loads(p.read_text())
rows=lambda p:list(csv.DictReader(p.open(),delimiter='\t'))
def counts(b):return dict(collections.Counter(l.split(b'\t',1)[0].decode() for l in b.splitlines()))
def verify(r):
 c=r['phase_iii_compact_recovery'];assert c['no_new_canonical_promotion'] is True and c['gate']=='NOT_READY'
 l=load(R/c['overlay_ledger']);b=load(R/c['last_confirmed_registered_baseline'])
 pins=load(R/'RECOVERY_EVIDENCE/REVIEWER_PINS.json')
 for rel,h in pins.items():assert sha(R/rel)==h,rel
 assert sha(R/c['last_confirmed_registered_baseline'])==l['phases'][c['latest_overlay_phase']]['baseline_sha256']
 assert b['baseline_kind'] in ('INCREMENTAL_HOST_CONFIRMED','FULL_RELEASE_HOST_CONFIRMED')
 assert b['toolchain']==(R/'lean-toolchain').read_text().strip()
 assert b['lake_manifest_sha256']==sha(R/'lake-manifest.json')
 inv={x['module']:x for x in rows(R/'tools/export/PROJECT_MODULES.tsv')}
 assert inv.keys()==b['modules'].keys()
 for n,m in b['modules'].items():assert m['source']==inv[n]['source'] and m['scope']==inv[n]['scope'] and m['sha256']==inv[n]['sha256']==sha(R/m['source']),n
 assert (R/c['host_pass']).read_text().startswith('PASS ')
 base=R/'PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL/graph.tsv';assert sha(base)==l['base_graph_sha256']
 assert counts(base.read_bytes())==l['base_counts']
 data=[];theorems={};mods=set()
 for phase,p in sorted(l['phases'].items()):
  g=R/p['graph_path'];q=R/p['premises_path'];assert sha(g)==p['graph_sha256'] and sha(q)==p['premises_sha256']
  if p.get('raw_evidence'):
   proof=load(R/p['raw_evidence']);rg=R/proof['raw_graph_path'];rp=R/proof['raw_premises_path']
   assert sha(rg)==proof['raw_graph_sha256'] and sha(rp)==proof['raw_premises_sha256']
   prior=set(b''.join(data).splitlines()); raw=rg.read_bytes().splitlines()
   names={v.split(b'\t')[1] for v in raw if v.startswith(b'N\t')}
   assert {v for v in prior if v.split(b'\t')[1] in names}<=set(raw)
   assert g.read_bytes().splitlines()==[v for v in raw if v not in prior]
   prior_p={v for ph,ent in l['phases'].items() if ph<phase for v in (R/ent['premises_path']).read_bytes().splitlines() if v.startswith((b'T\t',b'B\t'))}
   raw_p=[v for v in rp.read_bytes().splitlines() if v.startswith((b'T\t',b'B\t'))]
   names_p={v.split(b'\t')[1] for v in raw_p if v.startswith(b'T\t')}
   assert {v for v in prior_p if v.split(b'\t')[1] in names_p}<=set(raw_p)
   assert q.read_bytes().splitlines()==[v for v in raw_p if v not in prior_p]
  assert counts(g.read_bytes())==p['actual_counts'];data.append(g.read_bytes())
  for line in q.read_text().splitlines():
   v=line.split('\t')
   if v[0]=='M':mods.add(v[1])
   if v[0]=='T':
    _,name,mod,internal,typ,*_=v
    if name in theorems:
     assert any(name==ex['name'] and theorems[name][0]==ex['original_owner'] and mod==ex['later_export_owner'] for ex in l.get('overlapping_generated_declarations',[l['overlapping_generated_declaration']])) and theorems[name][1:]==(internal=='true',typ),name
    else:theorems[name]=(mod,internal=='true',typ)
 combined=b''.join(data);actual=R/'CURRENT_KERNEL_OVERLAY/ACTUAL_KERNEL_DELTA.tsv'
 assert combined==actual.read_bytes() and sha(actual)==l['delta_graph_sha256']
 assert counts(combined)==l['delta_counts']
 assert dict(collections.Counter(l['base_counts'])+collections.Counter(l['delta_counts']))==l['combined_counts']
 assert len(mods)==l['registry_merge']['module_records'] and len(theorems)==l['registry_merge']['theorem_records']
 for name,(mod,internal,typ) in theorems.items():
  t=r['satzindex'][name];owner=next((ex['registry_owner'] for ex in l.get('registry_owner_exceptions',[l['registry_owner_exception']]) if name==ex['name'] and mod==ex['export_owner']),mod);assert (t['modul'],t['intern'],t['typ'])==(owner,internal,typ),name
 assert sha(R/'RESEARCH_REGISTRY.json')==l['registry_merge']['registry_sha256']
 scope=rows(R/l['registry_scope_file']);assert len(scope)==l['public_targets']
 for x in scope:
  if x['declaration'] in theorems: assert theorems[x['declaration']][0]==x['module'] and x['signature']==theorems[x['declaration']][2]
  else: assert any(line.startswith(('N\t'+x['declaration']+'\t'+x['module']+'\t').encode()) for line in combined.splitlines()) and not x['signature']
  assert inv[x['module']]['sha256']==x['source_sha256']
 # A failed candidate phase is not an isolated-host PASS.
 idx=R/c['candidate_index']; cand=check_candidate_index(idx,idx.parent)
 assert len(cand)==r['phase_iii_current_status']['candidate_public_declarations']
 assert all(idx.parent.name+'.'+Path(x['file']).stem not in inv for x in cand)
 assert 'HOST GUARD PASS' in (R/c['isolated_guard']).read_text()
 iso=rows(R/c['isolated_index']); assert len(iso)==r['phase_iii_current_status']['isolated_kernelchecked_public_declarations']
 for x in iso:
  p=R/'PHASE_III'/x['module'].replace('.','/');p=p.with_suffix('.lean')
  assert sha(p)==x['source_sha256'] and x['status']=='ISOLATED_KERNEL_CHECKED'
  log=R/'RECOVERY_EVIDENCE'/x['log'];assert sha(log)==x['log_sha256']
  assert set(filter(None,(a.strip() for a in x['axioms'].split(','))))<={'propext','Quot.sound'}
 # Verify archived object mappings, not historic ZIP presence in working tree.
 cold=load(R/'PHASE_II/LEGACY_ROOT_EVIDENCE/RECOVERY_ARCHIVE_0157.json');index=rows(R/'PHASE_II/ARCHIV_INDEX.tsv')
 matches=[x for x in index if x['quelle_zip_sha256']==cold['sha256'] and x['quelle_zip_name']==cold['archive']]
 assert len(matches)==cold['paths'] and len({x['sha256'] for x in matches})==cold['objects']
 assert all(x['zip_member']=='objects/'+x['sha256'] for x in matches)
 print('PASS compact host evidence, graph overlay and exact registry bindings; new candidates remain UNELABORATED/NOT_READY:',len(inv),len(theorems),len(cand))
if __name__=='__main__':verify(load(R/'RESEARCH_REGISTRY.json'))
