#!/usr/bin/env python3
import re,sys
from pathlib import Path
assert len(sys.argv)==2
s=Path(sys.argv[1]).read_text()
expected=Path(__file__).with_name('R94_ExpectedProfiles.txt').read_text().splitlines()
assert 'error:' not in s, 'Lean errors in audit log'
assert not any(x in s for x in ('sorryAx','Classical.choice','admitAx')),'forbidden axioms'
rows=[]
for line in s.splitlines():
    m=re.search(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^]]*)\]",line)
    if m:rows.append((m.group(1),{x.strip() for x in m.group(2).split(',') if x.strip()}));continue
    m=re.search(r"'LocalStar\.Rootless\.([^']+)' does not depend on any axioms",line)
    if m:rows.append((m.group(1),set()))
assert [name for name,ax in rows]==expected, ([name for name,ax in rows],expected)
assert all(ax <= {'propext','Quot.sound'} for _,ax in rows),rows
print('PASS exactly',len(rows),'axiom profiles')
