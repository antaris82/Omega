#!/usr/bin/env python3
"""Rev48 regression: former transitive locks retained as review evidence, never action bans."""
import json
from pathlib import Path
from validate_astra_actions import validate,HEADS,PRIORITY
P=Path(__file__).resolve().parent
p=json.loads((P/'ASTRA_PREMISE_SCOPE.json').read_text())
assert len(HEADS)==47 and len(PRIORITY)==32
assert len(p['certified_implication_witnesses'])==26
for h in PRIORITY:
    assert validate({'schema':'cnna.astra-actions.v3','actions':[{'kind':'attempt_global_derivation','source_declaration':h,'premise_head':h}]})
assert p['global_derivation']['permission']=='allowed_for_all_registered_heads'
print('PASS Rev48: prior 32 strength heads are annotated, not vetoed')
