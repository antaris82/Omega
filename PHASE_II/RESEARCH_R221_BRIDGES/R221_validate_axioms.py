#!/usr/bin/env python3
import re,sys
from pathlib import Path
assert len(sys.argv)==2
root=Path(__file__).resolve().parent
source=(root/'R221_Bruecken_Lean_Kandidaten.lean').read_text()
expected=re.findall(r'^#print axioms LocalStar\.Rootless\.(\w+)\s*$',source,re.M)
assert len(expected)==len(set(expected))==9,expected
s=Path(sys.argv[1]).read_text()
assert 'error:' not in s and not any(x in s for x in ('sorryAx','Classical.choice','admitAx','unknown constant'))
rows=[]
for line in s.splitlines():
 m=re.fullmatch(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",line.strip())
 if m:rows.append((m.group(1),{x.strip() for x in m.group(2).split(',') if x.strip()}));continue
 m=re.fullmatch(r"'LocalStar\.Rootless\.([^']+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
assert [n for n,ax in rows]==expected,([n for n,ax in rows],expected)
assert all(ax <= {'propext','Quot.sound'} for n,ax in rows),rows
print('PASS exactly nine R221 declaration axiom profiles, only propext/Quot.sound (possibly none)')
