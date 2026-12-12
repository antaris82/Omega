#!/usr/bin/env python3
from pathlib import Path
import re,sys
assert len(sys.argv)==2
s=Path(sys.argv[1]).read_text()
expected=Path(__file__).with_name('R218_ExpectedProfiles.txt').read_text().splitlines()
assert 'error:' not in s and not any(y in s for y in ('sorryAx','Classical.choice','admitAx')),'Lean error or forbidden axiom'
rows=[]
for line in s.splitlines():
 m=re.fullmatch(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^]]*)\]",line.strip())
 if m:rows.append((m.group(1),set(y.strip() for y in m.group(2).split(',') if y.strip())));continue
 m=re.fullmatch(r"'LocalStar\.Rootless\.([^']+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
assert [n for n,a in rows]==expected,([n for n,a in rows],expected)
assert all(a <= {'propext','Quot.sound'} for n,a in rows),rows
assert len(rows)==41,len(rows)
print('PASS exactly 41 distinct R96C axioms profiles (propext/Quot.sound only)')
