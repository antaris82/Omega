#!/usr/bin/env python3
from pathlib import Path
import csv,json,hashlib,tomllib,re,zipfile,subprocess,sys
ROOT=Path(__file__).resolve().parents[2];D=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
idx=json.loads((D/'INTEGRATION_INDEX.json').read_text());reg=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
assert len(reg['modules'])==reg['meta']['coverage']['lake_modules']>=1521
assert reg['meta']['coverage']['libraries']>=236
assert len(idx['integrated_modules'])==2 and idx['combined_R58_kernel_status']=='HOST_CONFIRMED_BY_HANDOFF_NOT_RERUN_HERE'
mods={m['m']:m for m in reg['modules']}
cfg=tomllib.loads((ROOT/'lakefile.toml').read_text());assert len(cfg['lean_lib'])>=236 and 'R193_R56R57Closure' in cfg['defaultTargets']
lib=next(x for x in cfg['lean_lib'] if x['name']=='R193_R56R57Closure')
assert set(lib['globs'])=={m['module'] for m in idx['integrated_modules']}
with (ROOT/'tools/export/PROJECT_MODULES.tsv').open() as h:inv={a['module']:a for a in csv.DictReader(h,delimiter='\t')}
assert len(inv)>=1521
export=(ROOT/'tools/export/ExportDeps_All.lean').read_text()
all_names=[]
for m in idx['integrated_modules']:
 p=ROOT/m['source'];assert sha(p)==m['source_sha256'],m['module']
 assert inv[m['module']]['sha256']==m['source_sha256']
 assert mods[m['module']]['source_sha256_rev31']==m['source_sha256']
 assert 'import '+m['module']+'\n' in export
 assert '  `'+m['module'] in export
 assert re.findall(r'^import ([\w.]+)$',p.read_text(),re.M)==m['imports']
 all_names.extend(m['theorem_names'])
assert len(all_names)==18 and len(set(all_names))==18
# Exact theorem-section comparison: the full R57C source *contains* the
# independently patched R56 source and original R57 source without proof drift.
combined=(ROOT/'Interfaces/LocalGlobalBridge/ConsolidatedR58/StarOmegaG173.lean').read_text()
for path,name in [('PHASE_II/RESEARCH_R56/STAGED/R56FiniteDtNPolarizationBridge.lean','r56_freeCross_eq_independentFlux'),('PHASE_II/RESEARCH_R57/STAGED/R57StarChartCorrection.lean','r57_global_dropB_inconsistent')]:
 text=(ROOT/path).read_text();a=text.index('theorem '+name);b=text.index('\nend LocalStar.Rootless',a)
 assert text[a:b].strip() in combined,('COPIED_PROOF_MISMATCH',path)

assert set(re.findall(r'^#print axioms LocalStar.Rootless.(\w+)$',(D/'R58_FullAxiomAudit.lean').read_text(),re.M))==set(all_names)
old=ROOT/'PHASE_II/CONSOLIDATION_R58/EVIDENCE/R56FiniteDtNPolarizationBridge_UNPATCHED_ORIGINAL.lean'
new=ROOT/'PHASE_II/RESEARCH_R56/STAGED/R56FiniteDtNPolarizationBridge.lean'
assert sha(old)==idx['R56_original_sha256'] and sha(new)==idx['R56_fixed_sha256']
assert 'hselection : C.terminals.memB = dropB v' in old.read_text()
assert 'hselection : ∀ w, InL w (FTree.starTree v).verts →' in new.read_text()
assert 'hselection : C.terminals.memB = dropB v' not in new.read_text()
with (ROOT/'PHASE_II/RESEARCH_R57/REVIEW_SUPERSESSIONS.tsv').open() as h:revs=list(csv.DictReader(h,delimiter='\t'))
assert len(revs)==1 and revs[0]['old_source']==old.relative_to(ROOT).as_posix() and revs[0]['old_sha256']==sha(old)
assert len(json.loads((D/'FINDINGS.json').read_text())['items'])==6
with (D/'OPEN_PROOF_OBLIGATIONS.tsv').open() as h: assert len(list(csv.DictReader(h,delimiter='\t')))==7
# Complete original user-supplied R57/R57C actual theorem profiles, not a generic PASS flag.
logs=ROOT/'PHASE_II/CONSOLIDATION_R58/EVIDENCE/R57_HOST_LOGS.zip';assert sha(logs)==idx['R57_logs_sha256']
with zipfile.ZipFile(logs) as z:
 assert z.testzip() is None
 def tested(log,name):
  m=re.search(r"'"+re.escape(name)+r"' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log)
  assert m,name
  assert set(x.strip() for x in (m.group(2) or '').split(',') if x.strip())<={'propext','Quot.sound'},name
 for name in re.findall(r'^#print axioms (\S+)$',(ROOT/'PHASE_II/RESEARCH_R57/STAGED/R57StarChartCorrection.lean').read_text(),re.M):
  tested(z.read('R57_HOST_LOGS/R57StarChartCorrection.log').decode(),name)
 tested(z.read('R57_HOST_LOGS/R57C_StarOmegaG173.log').decode(),'LocalStar.Rootless.r57C_starOmega_G173_offdiag')
 tested(z.read('R57_HOST_LOGS/R57C_StarOmegaG173_hb0.log').decode(),'LocalStar.Rootless.r57C_starOmega_G173_offdiag')
for name in ['R56-D3','R57-C1']:
 assert name in (ROOT/'PHASE_II/RESEARCH_R56/FINDINGS.json').read_text() or name in (ROOT/'PHASE_II/RESEARCH_R57/FINDINGS.json').read_text()
print('PASS R58 static integration: historical 1521 source baseline, >=236 libraries, two byte-exact modules, 18 audit queries, impossible original preserved; R58 external host evidence referred to in handoff, NO kernel run in this checker')
