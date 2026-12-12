#!/usr/bin/env python3
"""Rev42 evidence/migration consistency checks; not a Lean proof checker."""
from pathlib import Path
import csv, hashlib, json, re
from collections import Counter
ROOT=Path(__file__).resolve().parents[2]
DOC=Path(__file__).resolve().parent
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
rows=list(csv.DictReader((DOC/'LANGUAGE_INVENTORY.tsv').open(),delimiter='\t'))
assert len(rows)==74
assert sum(r['language_triage']=='de_likely' for r in rows)==67
assert sum(r['language_triage']=='en_likely' for r in rows)==1
assert sum(r['language_triage']=='mixed_or_technical' for r in rows)==6
for r in rows:
 p=ROOT/r['source_path']; assert p.exists(),r['source_path']
 assert p.stat().st_size==int(r['bytes']),r['source_path']
for r in csv.DictReader((DOC/'EVIDENCE_SHA256.tsv').open(),delimiter='\t'):
 p=DOC/r['path'];assert p.exists() and sha(p)==r['sha256'],r['path']
orig=json.loads((ROOT/'PHASE_II/FADENKLASSIFIKATION_REV41/ERGEBNISSE/ASTRA_GATE_REV41.json').read_text());assert orig['status']=='NOT_READY_FOR_ASTRA'
new=json.loads((DOC/'PRE_ASTRA_GATE.json').read_text());assert new['status']=='NOT_READY_FOR_ASTRA'
assert len(new['release_blockers'])>=6
assert new['checked']['lean_module_inventory']==len(json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())['modules'])
members=list(csv.DictReader((DOC/'EVIDENCE/TRANCHE2_MITGLIEDSCHAFTEN_T39_T43.tsv').open(),delimiter='\t'))
assert len(members)==103
assert Counter(r['entscheidung'] for r in members)=={'bestaetigen':85,'verschieben':18}
for r in members:
 p=ROOT/r['pfad']
 assert p.is_file() and sha(p)==r['quellenhash'], ('review-source-mismatch',r['pfad'])
claims=list(csv.DictReader((DOC/'EVIDENCE/TRANCHE2_ZIELSAETZE_T39_T43.tsv').open(),delimiter='\t'))
assert len(claims)==40
for c in claims:
 path,line=c['Quelldatei:Zeile'].rsplit(':',1)
 source=ROOT/path
 assert source.exists(),path
 content=source.read_text().splitlines()
 assert 1<=int(line)<=len(content)
 decl=c['voller_name'].split('.')[-1]
 assert re.search(r'\b(?:theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+(?:\S*\.)?'+re.escape(decl)+r'(?![A-Za-z_0-9])',content[int(line)-1]),(path,line,decl)
print('PASS Rev42 documentation: 74 historical Markdown, 103 exact membership hashes, 40 exact theorem anchors, staged evidence, fail-closed gate')
