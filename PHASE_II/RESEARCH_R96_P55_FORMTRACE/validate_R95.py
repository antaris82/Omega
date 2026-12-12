#!/usr/bin/env python3
from pathlib import Path
import re,sys
assert len(sys.argv)==2
s=Path(sys.argv[1]).read_text()
expected=Path(__file__).with_name('R95_ExpectedProfiles.txt').read_text().splitlines()
assert 'error:' not in s, 'Lean errors'
assert not any(x in s for x in ('sorryAx','Classical.choice','admitAx')), 'Forbidden axiom'
rows=[]
for line in s.splitlines():
 m=re.search(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^]]*)\]",line)
 if m: rows.append((m.group(1),{a.strip() for a in m.group(2).split(',') if a.strip()})); continue
 m=re.search(r"'LocalStar\.Rootless\.([^']+)' does not depend on any axioms",line)
 if m: rows.append((m.group(1),set()))
assert [n for n,_ in rows]==expected,([n for n,_ in rows],expected)
assert all(a<= {'propext','Quot.sound'} for _,a in rows),rows
print('PASS exactly',len(rows),'axiom profiles')
