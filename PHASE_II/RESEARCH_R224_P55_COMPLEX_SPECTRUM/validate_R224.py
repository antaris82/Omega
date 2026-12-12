#!/usr/bin/env python3
from pathlib import Path
import re,sys
assert len(sys.argv)==2
log=Path(sys.argv[1]).read_text()
assert not any(x in log for x in ('error:','sorryAx','Classical.choice','admitAx','unknown constant'))
rows=[]
for line in log.splitlines():
 m=re.fullmatch(r"'([\w.]+)' depends on axioms: \[([^]]*)\]",line.strip())
 if m:rows.append((m.group(1),set(s.strip() for s in m.group(2).split(',') if s.strip())));continue
 m=re.fullmatch(r"'([\w.]+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
expected=Path(__file__).with_name('R224_ExpectedProfiles.txt').read_text().splitlines()
assert [n for n,_ in rows]==expected,(rows,expected)
assert all(ax<={'propext','Quot.sound'} for n,ax in rows)
print('PASS R224 four P55 plane declarations, no forbidden axioms. Spectral projectors are NOT Lean-proved in this file.')
