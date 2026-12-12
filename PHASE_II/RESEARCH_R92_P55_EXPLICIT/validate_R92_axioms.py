#!/usr/bin/env python3
"""Fail closed: exactly six theorem profiles, only propext/Quot.sound.
Axiom-free theorems are also acceptable.
"""
import re,sys
from pathlib import Path
s=Path(sys.argv[1]).read_text()
expected=Path(__file__).with_name('P55_R92_ExpectedProfiles.txt').read_text().splitlines()
assert not re.search(r'(^|\n).*error:',s), 'Lean reported errors'
assert not any(x in s for x in ('sorryAx','Classical.choice','admitAx')),'forbidden axiom'
rows=[]
for raw in s.splitlines():
 m=re.search(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^]]*)\]",raw)
 if m:
  rows.append((m.group(1),set(x.strip() for x in m.group(2).split(',') if x.strip())))
  continue
 m=re.search(r"'LocalStar\.Rootless\.([^']+)' does not depend on any axioms",raw)
 if m:rows.append((m.group(1),set()))
assert [x[0] for x in rows]==expected,([x[0] for x in rows],expected)
for name,ax in rows:
 assert ax <= {'propext','Quot.sound'},(name,ax)
print('PASS exactly',len(rows),'new R92 P55 axiom profiles (no new axioms)')
