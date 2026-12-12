#!/usr/bin/env python3
import re,sys
from pathlib import Path
text=Path(sys.argv[1]).read_text()
want=(Path(__file__).parent/'EXPECTED_AXIOMS.txt').read_text().splitlines()
assert not re.search(r'(^|\n).*error:', text), 'Lean error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^]]*)\]$",text,re.M)
assert [r[0] for r in rows]==want,('expected exact ordered names',want,'got', [r[0] for r in rows])
for n,s in rows:
  axi={x.strip() for x in s.split(',') if x.strip()}
  assert axi <= {'propext','Quot.sound'},(n,axi)
print('PASS exactly',len(rows),'R82 source theorem profiles')
