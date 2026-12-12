#!/usr/bin/env python3
"""Fail-closed parse for the actual new module axiom log."""
import re,sys,pathlib,json
here=pathlib.Path(__file__).resolve().parent
names=[x['name'] for x in json.loads((here/'NEW_THEOREM_ANCHORS.json').read_text())]
log=pathlib.Path(sys.argv[1]).read_text()
for bad in ['sorryAx','Classical.choice','error:','declaration uses `sorry`']:
    assert bad not in log, ('forbidden or failed:',bad)
for name in names:
    matches=[x for x in log.splitlines() if x.startswith("'"+name+"' ")]
    assert len(matches)==1,(name,len(matches))
    text=matches[0]
    if 'does not depend on any axioms' in text:continue
    m=re.search(r'depends on axioms: \[([^]]*)\]',text)
    assert m,(name,text)
    axioms={s.strip() for s in m.group(1).split(',')}
    assert axioms <= {'propext','Quot.sound'},(name,axioms)
print('PASS',len(names),'new theorem axiom declarations and no forbidden axioms')
