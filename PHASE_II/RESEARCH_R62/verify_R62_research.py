#!/usr/bin/env python3
"""R62 static closed-world validation: project sources, actual R61 host provenance, unapproved candidate boundaries."""
from pathlib import Path
import csv,json,hashlib,re,sys
root=Path(__file__).resolve().parents[2]
here=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
r=json.loads((root/'RESEARCH_REGISTRY.json').read_text())
modules={m['m']:m for m in r['modules']}
assert len(modules)>=1524
f=json.loads((here/'FINDINGS.json').read_text())
assert {x['id'] for x in f['findings']}=={'R62-E01','R62-D01','R62-C01','R62-F01'}
for x in f['findings']:
 if x['source'].startswith('CANDIDATES/'):
  assert x['status']=='LEAN_CANDIDATE_NOT_KERNEL_TESTED'
  assert sha(here/x['source'])==x['source_sha256']
  # Sources remain historical R62 candidates; their byte-identical integrated copies are valid.
  name=('ConsolidatedR62.EnergyLimitCross' if x['source'].endswith('EnergyLimitCross.lean') else 'ConsolidatedR62.ThreeChildrenTriangle')
  if name in modules: assert sha(root/modules[name]['p'])==x['source_sha256']
fr=here/'FRONTIER';md=json.loads((fr/'METADATA.json').read_text())
assert md['counts']=={'modules':1524,'environment_constants':33207,'graph_nodes':26252,'raw_T':260714,'raw_V':544939,'external_T_refs':56155,'external_V_refs':179042,'old_memberships':1481,'frontier_rows':6760,'anchor_rows':18}
# R61 DAG source hash is deliberately frozen as historical provenance.
assert md['source_sha256']['RESEARCH_REGISTRY.json']=='f58878d9ca8fde023f61ae925b83130ba012289606f853ef5a2774d1ea05ef85'
for name,h in md['output_sha256'].items():assert sha(fr/name)==h
with (fr/'FRONTIER_70_R61.tsv').open() as h:assert sum(1 for _ in h)-1==6760
with (fr/'THREADS_70_R61.tsv').open() as h:assert sum(1 for _ in h)-1==70
with (here/'SOURCE_ANCHORS.tsv').open() as h:anchors=list(csv.DictReader(h,delimiter='\t'))
assert len(anchors)==13
for a in anchors:
 m=modules[a['lake_module']]
 assert m['p']==a['path']
 p=root/a['path'];assert sha(p)==a['sha256']
 l=p.read_text().splitlines()[int(a['line'])-1]
 assert re.match(r'^\s*(?:theorem|lemma|def|structure)\s+'+re.escape(a['declaration'])+r'(?![A-Za-z0-9_])',l)
# Verify that an HTML visualization is a visualization, NOT purportedly peer-reviewed.
html=(here/'FADENFRONT_R61_INTERAKTIV.html').read_text()
assert 'Keine redaktionelle Freigabe' in html and 'Hilbertraum' in html
assert not (root/'PHASE_II/RESEARCH_R62/CANDIDATES').resolve().is_relative_to(root/'Interfaces')
print('PASS R62 HISTORICAL SNAPSHOT static research integrity',len(anchors),'source anchors, 70 old threads, 6760 unreviewed graph frontier records, 2 untested Lean candidates')
