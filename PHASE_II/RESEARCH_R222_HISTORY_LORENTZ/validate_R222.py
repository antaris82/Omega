#!/usr/bin/env python3
from pathlib import Path
import re,sys
assert len(sys.argv)==2
src=Path(__file__).with_name('R222_ExpectedProfiles.txt').read_text().splitlines()
s=Path(sys.argv[1]).read_text()
assert 'error:' not in s and not any(x in s for x in ('sorryAx','admitAx','Classical.choice','unknown constant'))
rows=[]
for line in s.splitlines():
 m=re.fullmatch(r"'LocalStar\.PLie\.([^']+)' depends on axioms: \[([^\]]*)\]",line.strip())
 if m:rows.append((m.group(1),{v.strip() for v in m.group(2).split(',') if v.strip()}));continue
 m=re.fullmatch(r"'LocalStar\.PLie\.([^']+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
assert [n for n,_ in rows]==src,([n for n,_ in rows],src)
assert len(rows)==19 and all(ax<={'propext','Quot.sound'} for _,ax in rows)
print('R222 PASS exactly 19 declaration profiles; only propext, Quot.sound or none. The B13 Gram bridge remains open.')
