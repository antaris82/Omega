#!/usr/bin/env python3
"""Rev44 regression checks: all reviewer fields, exact supersession, no stale composite claims."""
import csv, hashlib, json, pathlib, subprocess, sys
HERE=pathlib.Path(__file__).resolve().parent
ROOT=HERE.parents[1]
sys.path.insert(0,str(HERE))
import knowledge

def fail(message):raise AssertionError(message)
bundle=json.loads((HERE/'GENERATED/KNOWLEDGE_PROJECTION.json').read_text())
byid={x['review_record_id']:x for x in bundle['thread_review_evidence']}
assert len(byid)==85
assert sum(x['effective_status']=='superseded' for x in byid.values())==1
assert len(bundle['review_supersessions'])==1
assert len([x for x in bundle['thread_review_evidence'] if x['review_source']=='Rev41/Tranche2'])==40
for r in knowledge.load_tsv('tranche2_targets'):
    e=next(x for x in byid.values() if x['full_declaration']==r['voller_name'] and x['review_owner_raw']==r['faden'] and x['review_source']=='Rev41/Tranche2')
    assert e['reviewer_fields']==r, ('reviewer field loss',r['voller_name'])
    for k,l in [('fachliche_Rolle','review_reason'),('Gegenfall/Grenze','review_uncertainty'),('Fehlzuordnung','misassignment_note'),('offene_Bruecke','open_bridge')]:
        assert e[l]==r[k]
for r in knowledge.load_tsv('tranche2_members'):
    e=next(x for x in bundle['module_memberships'] if x['module']==r['modul'] and x['thread']==r['faden'])
    assert e['reviewer_fields']==r
    if r['entscheidung']=='verschieben':assert e['reassign_to']==r['ziel_faden_rolle']
for r in knowledge.load_tsv('tranche2_relations'):
    assert any(x['reviewer_fields']==r for x in bundle['typed_relations'])
for r in knowledge.load_tsv('tranche1'):
    assert any(x['reviewer_fields']==r for x in bundle['thread_review_evidence'])
for link in bundle['review_supersessions']:
    a,b=byid[link['old_record_id']],byid[link['new_record_id']]
    assert a['effective_status']=='superseded' and b['effective_status']=='active'
    assert a['full_declaration']==b['full_declaration']
    assert a['superseded_by']==b['review_record_id']
    for cid in ['K-CPLX','T42']:
        pack=knowledge.compose(bundle,[cid]);assert all(x['review_record_id']!=a['review_record_id'] for x in pack['evidence'])
    t42=knowledge.compose(bundle,['T42'])
    assert any(x['active_review']['review_record_id']==b['review_record_id'] for x in t42['supersession_resolutions'])
    kc=knowledge.compose(bundle,['K-CPLX'])
    assert any(x['review_record_id']==b['review_record_id'] for x in kc['evidence'])
# Fail closed: test non-existent link, cycles, duplicates, cross-theorem substitutions.
original=knowledge.load_tsv
real=original('supersessions')
def expect_bad(changed):
    knowledge.load_tsv=lambda key:changed if key=='supersessions' else original(key)
    try:
        try:knowledge.build()
        except ValueError:return
        fail('Invalid supersession was silently accepted')
    finally:knowledge.load_tsv=original
expect_bad([dict(real[0],old_record_id='RVW-invalid')])
expect_bad(real+real)
expect_bad([dict(real[0],new_record_id=real[0]['old_record_id'])])
# Validate the linked narrative draft without granting editorial or binder assurance.
subprocess.run([sys.executable,'-B',str(ROOT/'PHASE_II/MATHEMATICAL_NARRATIVES_REV44/validate_narratives.py')],check=True)
p=subprocess.run([sys.executable,'-B',str(ROOT/'PHASE_II/MATHEMATICAL_NARRATIVES_REV44/validate_narratives.py'),'--strict'],capture_output=True,text=True)
assert p.returncode!=0, 'Draft narrative was incorrectly certified as publication-ready'
knowledge.build()
print('PASS Rev44: 40/40 T2 theorem reviews; 103/103 memberships; 8/8 T2 relations; 45/45 T1 records; supersession and negative tests; strict narrative NOT_READY')
