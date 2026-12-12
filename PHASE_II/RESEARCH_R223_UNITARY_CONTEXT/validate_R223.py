#!/usr/bin/env python3
from pathlib import Path
import sys,re
src=Path(__file__).with_name('R223_ExpectedProfiles.txt').read_text().splitlines()
assert len(sys.argv)==3
seen=[]
for x in sys.argv[1:]:
 s=Path(x).read_text()
 assert not any(w in s for w in ('error:', 'sorryAx', 'admitAx', 'Classical.choice', 'unknown constant'))
 for line in s.splitlines():
  m=re.fullmatch(r"'([\w.]+)' depends on axioms: \[([^]]*)\]",line.strip())
  if m: seen.append((m.group(1),set(a.strip() for a in m.group(2).split(',') if a.strip())));continue
  m=re.fullmatch(r"'([\w.]+)' does not depend on any axioms",line.strip())
  if m:seen.append((m.group(1),set()))
assert [n for n,ax in seen]==src,(seen,src)
assert all(ax<={'propext','Quot.sound'} for n,ax in seen)
print('R223 CANDIDATES HOST PASS: 4 profiles, no forbidden axioms; R223 research math not fully formalized')
