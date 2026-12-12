#!/usr/bin/env python3
from pathlib import Path
import csv,json,re
root=Path(__file__).resolve().parents[2]
r=json.loads((root/'RESEARCH_REGISTRY.json').read_text())
rows=list(csv.DictReader((root/'PHASE_II/NONCANONICAL_CLOSURE_REV37/NONCANONICAL_42.tsv').open(),delimiter='\t'))
keys={k for k,v in r['praemissen_klassen'].items() if v.get('kanonizitaet')=='nicht_kanonisch'}
assert len(rows)==len(keys)==42
assert {a['kopfklasse'] for a in rows}==keys
assert all(a['status_global']=='NICHT_GESCHLOSSEN' for a in rows)
assert r['meta']['coverage']['lake_modules']==1471
assert len(r['modules'])==1471
print('PASS closure ledger: 42/42, no unwarranted global promotions')
