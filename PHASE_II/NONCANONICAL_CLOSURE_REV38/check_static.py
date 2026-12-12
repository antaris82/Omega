from pathlib import Path
import json,csv
root=Path(__file__).resolve().parents[2]
r=json.loads((root/'RESEARCH_REGISTRY.json').read_text())
p=r['praemissen_klassen']; q=list(csv.DictReader((root/'PHASE_II/NONCANONICAL_CLOSURE_REV38/KOPFKLASSIFIKATION_481.tsv').open(),delimiter='\t'))
assert len(q)==481
assert sum(p[x['kopfklasse']]['kanonizitaet']=='kanonisch_im_geltungsbereich' for x in q)==455
assert sum(p[x['kopfklasse']]['kanonizitaet']=='ungeklaert' for x in q)==26
assert sum(v['kanonizitaet']=='nicht_kanonisch' for v in p.values())==47
assert len(r['modules'])==1472
print('REV38 STATIC PASS: 455 relative, 26 open, 47 noncanonical, 1472 modules')
