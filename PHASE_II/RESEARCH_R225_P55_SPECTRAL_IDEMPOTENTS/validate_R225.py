#!/usr/bin/env python3
from pathlib import Path
import sys,re
assert len(sys.argv)==2
log=Path(sys.argv[1]).read_text()
assert not any(s in log for s in ('error:','sorryAx','Classical.choice','admitAx','unknown constant')),log[-3000:]
rows=[]
for line in log.splitlines():
 m=re.fullmatch(r"'([\w.]+)' depends on axioms: \[([^]]*)\]",line.strip())
 if m:rows.append((m.group(1),set(x.strip() for x in m.group(2).split(',') if x.strip())));continue
 m=re.fullmatch(r"'([\w.]+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
expected=Path(__file__).with_name('R225_ExpectedProfiles.txt').read_text().splitlines()
assert [n for n,_ in rows]==expected,(rows,expected)
assert all(ax<={'propext','Quot.sound'} for _,ax in rows),rows
print('PASS six R225 source-coordinate theorems; Ppm algebra and Hermitian self-adjointness remain UNPROVED IN LEAN')
