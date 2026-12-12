#!/usr/bin/env python3
from pathlib import Path
import sys,re
D=Path(__file__).resolve().parent
OUT=Path(sys.argv[1]); expected=0
for src in (D/'STAGED').glob('*.lean'):
 names=re.findall(r'^#print axioms (\S+)$',src.read_text(),re.M)
 log=(OUT/src.with_suffix('.log').name).read_text(errors='replace')
 for name in names:
  m=re.search("'"+re.escape(name)+"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log)
  assert m,('missing axiom query',name)
  assert not m.group(1) or set(x.strip() for x in m.group(1).split(',') if x.strip())<=set(['propext','Quot.sound']),name
 expected+=len(names)
assert expected>=15,expected
print('PASS',expected,'staged R54 queried declarations; no axiom except propext / Quot.sound')
