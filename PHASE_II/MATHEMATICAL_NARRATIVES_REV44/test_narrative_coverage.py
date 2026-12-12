#!/usr/bin/env python3
"""Negative tests: the computed binder/axiom coverage must reject incomplete or wrong prose blocks."""
import copy, json, pathlib, sys
HERE=pathlib.Path(__file__).resolve().parent
sys.path.insert(0,str(HERE))
import validate_narratives as V
blocks=json.loads((HERE/'NARRATIVE_BLOCKS.json').read_text(encoding='utf-8'))
facts=json.loads((HERE/'DECL_FACTS.json').read_text(encoding='utf-8'))
b=blocks[0]
assert V.coverage(b,facts)[0]=='verified_from_current_environment'
def expect(mut,status,label):
    x=copy.deepcopy(b); f=copy.deepcopy(facts); mut(x,f)
    got=V.coverage(x,f)[0]
    assert got==status,(label,got)
expect(lambda x,f:x['hypotheses'].pop(),'coverage_mismatch','fehlende Hypothese')
expect(lambda x,f:x['objects'].pop(),'coverage_mismatch','fehlendes Objekt')
expect(lambda x,f:x['hypotheses'].append({'position':9,'binder':'hX','prose':'erfunden'}),'coverage_mismatch','erfundene Hypothese')
expect(lambda x,f:x['axiom_profile'].update(reported=['propext']),'coverage_mismatch','falsches Axiomprofil')
expect(lambda x,f:f['declarations'][x['declarations'][0]['name']]['axioms'].append('Classical.choice'),'coverage_mismatch','unzulässiges Axiom')
expect(lambda x,f:f['declarations'][x['declarations'][0]['name']].update(source_sha256='0'*64),'stale_environment_export','veralteter Export')
expect(lambda x,f:x['declarations'].append(dict(x['declarations'][0])),'not_certifiable_multi_declaration','Mehrfachdeklaration')
assert V.coverage(b,None)[0]=='no_environment_export'
print('PASS narrative coverage negative tests: 8/8')
