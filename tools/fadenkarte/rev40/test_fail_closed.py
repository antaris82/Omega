#!/usr/bin/env python3
"""Offline negative regression tests: invalid taxonomy must be rejected."""
import json,sys,tempfile,shutil,subprocess
from pathlib import Path
ROOT=Path(__file__).resolve().parents[3]
OUT=ROOT/'PHASE_II'/'FADENKLASSIFIKATION_REV40'
FILE=['FADEN_TAXONOMIE.json','FADEN_ZIELE_KANDIDAT.json','FADEN_TAXONOMIE_SUMMARY.json',
 'FUTURE_PRAEMISSEN_73.json','ASTRA_READINESS_GATE.json','MODULE_ZUORDNUNG_1472.tsv','BEZIEHUNGEN_TYPISIERT.tsv']
with tempfile.TemporaryDirectory() as d:
 temp=Path(d)
 for n in FILE:shutil.copy2(OUT/n,temp/n)
 check=[sys.executable,str(ROOT/'tools/fadenkarte/rev40/validate_taxonomy.py'),str(ROOT),str(temp)]
 assert subprocess.run(check,capture_output=True).returncode==0
 def test_file(name,modify):
  orig=(temp/name).read_text()
  data=json.loads(orig);modify(data)
  (temp/name).write_text(json.dumps(data,ensure_ascii=False))
  p=subprocess.run(check,capture_output=True)
  assert p.returncode!=0,(name,p.stdout,p.stderr)
  (temp/name).write_text(orig)
 test_file('FADEN_TAXONOMIE.json',lambda j:j['faeden'].append(j['faeden'][0]))
 test_file('FADEN_ZIELE_KANDIDAT.json',lambda j:j['hauptfaeden'][0]['zielkandidaten'].append('Fake.Lean.Theorem'))
 test_file('FADEN_TAXONOMIE.json',lambda j:j['unterfaeden'].__setitem__(0,dict(j['unterfaeden'][0],teil_von=j['unterfaeden'][0]['id'])))
 test_file('ASTRA_READINESS_GATE.json',lambda j:j.__setitem__('status','READY_FOR_ASTRA'))
print('PASS fail-closed: doppelte Faeden, falsches Ziel, Parent-Zyklus, unberechtigte ASTRA-Freigabe')
