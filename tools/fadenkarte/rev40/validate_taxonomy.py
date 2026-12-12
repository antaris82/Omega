#!/usr/bin/env python3
"""Fail-closed QA for CNNA thread taxonomy. Not a Lean kernel test."""
import csv,json,sys,collections,hashlib
from pathlib import Path
R=Path(sys.argv[1]);O=Path(sys.argv[2]);c=json.loads((O/'FADEN_TAXONOMIE.json').read_text());reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
sg=json.loads((O/'FADEN_TAXONOMIE_SUMMARY.json').read_text());goal=json.loads((O/'FADEN_ZIELE_KANDIDAT.json').read_text());pr=json.loads((O/'FUTURE_PRAEMISSEN_73.json').read_text());readiness=json.loads((O/'ASTRA_READINESS_GATE.json').read_text())
ths={x['id'] for x in reg['threads']};mc={x['m']:x for x in reg['modules']};claim={x['id'] for x in c['faeden']};co={x['id'] for x in c['komplexe']};ds={x['id'] for x in c['disziplinen']}
assert len(ths)==len(claim)==len(c['faeden'])==70 and ths==claim
assert len(co)==25 and len(ds)==16
assert len(c['unterfaeden'])==60
assert all(set(x['komplexe'])<=co and set(x['komplexe'].values())<= {'haupt','neben'} for x in c['faeden'])
assert all(set(x['disziplinen'])<=ds for x in c['komplexe'])
p={u['id']:u['teil_von'] for u in c['unterfaeden']}
assert len(p)==60 and len(set(p))==60
for key in p:
 seen=set();cur=key
 while cur in p:
  assert cur not in seen;seen.add(cur);cur=p[cur]
 assert cur in ths
assert {x['id'] for x in goal['hauptfaeden']}==ths
assert {x['id'] for x in goal['unterfaeden']}==set(p)
assert all(t['zielkandidaten'] for t in goal['hauptfaeden'])
assert all(t['quellmodule_anzahl']>0 and t['zielkandidaten'] for t in goal['unterfaeden'])
for t in goal['hauptfaeden']:
 assert t['status']=='redaktionelle_pruefung_offen'
 for n in t['zielkandidaten']:
  assert n in reg['satzindex'] and reg['satzindex'][n]['modul'] in mc,(t['id'],n)
for t in goal['unterfaeden']:
 for n in t['zielkandidaten']:
  assert n in reg['satzindex'] and reg['satzindex'][n]['modul'] in mc,(t['id'],n)
rows=list(csv.DictReader((O/'MODULE_ZUORDNUNG_1472.tsv').open(),delimiter='\t'))
assert len(rows)==len(mc)==1472 and {x['modul'] for x in rows}==set(mc)
cnt=collections.Counter(x['status'] for x in rows)
assert cnt=={'registermitgliedschaft_vorhanden':860,'infrastruktur_verifikation':136,'fachgegenstand_quellgeprueft_primar':17,'mehrfachvorschlag_unbestaetigt':459},cnt
for row in rows:
 assert row['pfad']==mc[row['modul']]['p']
 if row['status'] not in ('infrastruktur_verifikation','registermitgliedschaft_vorhanden'):
  assert row['primaervorschlag'] in ths
assert len(pr)==73 and len({x['id'] for x in pr})==73
assert sum(x['bisherige_klassifikation']=='ungeklaert' for x in pr)==26
assert sum(x['bisherige_klassifikation']=='nicht_kanonisch' for x in pr)==47
assert {x['kopf'] for x in pr}=={k for k,v in reg['praemissen_klassen'].items() if v['kanonizitaet']!='kanonisch_im_geltungsbereich'}
rel=list(csv.DictReader((O/'BEZIEHUNGEN_TYPISIERT.tsv').open(),delimiter='\t'))
assert len(rel)==1534
assert all(x['typ'] not in ('transportiert','obstruiert') for x in rel)
assert readiness['status']=='NOT_READY_FOR_ASTRA' and readiness['noch_unbestaetigte_neue_zuordnungen']==459
assert all(x['zieltheoreme_redaktionell_endgueltig_bestaetigt']==0 for x in [readiness])
print('PASS SOURCE-CONSISTENCY',len(mc),'Module, 70 Fäden, 25 Komplexe, 60 Unterfäden, 73 Prämissenakten; Astra NOT_READY')
