#!/usr/bin/env python3
"""Review evidence and gate validator. Never confuses theorem existence with end-goal selection."""
import csv,json,sys
from pathlib import Path
root,out=map(Path,sys.argv[1:3]);base=root/'PHASE_II/FADENKLASSIFIKATION_REV41/CLAUDE_ORIGINAL'
read=lambda f:list(csv.DictReader((out/f).open(encoding='utf-8'),delimiter='\t'))
summary=json.loads((out/'SUMMARY_REV41.json').read_text())
gate=json.loads((out/'ASTRA_GATE_REV41.json').read_text())
review=read('TRANCHE1_QUELLGEPRUEFT_45.tsv');edges=read('ALLE_ALTEN_MITGLIEDSCHAFTEN_REVIEW.tsv');legacy=read('ALTZIELE_280_ENTWERTET.tsv');relations=read('BEZIEHUNGEN_TRANCHE1_GEPRUEFT.tsv');queue=read('VOLLSTAENDIGE_ZIELPRUEFQUEUE_70.tsv')
assert len(review)==45 and len(edges)==summary['all_old_membership_edges']==1481
assert len(legacy)==280 and len(relations)==9 and len(queue)==summary['reader_queue_rows']
assert len({x['deklaration'] for x in legacy})==213
assert sum(x['status']=='altt18_ueberhang_B13' for x in edges)==14
assert not any(x['wirksames_endziel']!='nein' for x in legacy)
assert all(x['redaktionell_freigegeben']=='nein' for x in review)
assert all(x['pruefstatus']=='offene_semantische_endzielpruefung' for x in queue)
assert gate['status']=='NOT_READY_FOR_ASTRA' and gate['astrolauf_ausgefuehrt'] is False
c=json.loads((out/'TAXONOMIE_REV41_KANDIDAT.json').read_text());names={x['id'] for x in c['unterfaeden']};assert len(names)==61 and 'U-42-SPLIT' in names
assert len(c['faeden'])==70
current=json.loads((out/'WIRKSAME_FADENZIELE_REV41.json').read_text());assert len(current['faeden'])==70
positive={(x['faden_oder_unterfaden'],x['zieldeklaration']) for x in review if x['als_endziel_quellbestaetigt']=='ja'}
for t in current['faeden']:
    for x in t['zielsaetze']:
        assert (t['id'],x['theorem']) in positive
for u,entries in current['unterfaeden_ziele'].items():
    for x in entries:assert (u,x['theorem']) in positive
assert not any(x['status']=='READY_FOR_ASTRA' for x in [gate])
print(f"PASS REV41 REVIEW: {len(review)} Quelle-Ziel-Entscheidungen, {len(edges)} Altmitgliedschaften, {len(queue)} Prüfeinträge; Astra NOT_READY")
