#!/usr/bin/env python3
import re,sys
from pathlib import Path
text=Path(sys.argv[1]).read_text()
want=(Path(__file__).parent/'EXPECTED_AXIOMS.txt').read_text().splitlines()
assert not re.search(r'(^|\n).*error:',text), 'Lean error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^]]*)\]$",text,re.M)
assert [n for n,_ in rows]==want,('expected exact profiles',want,'got',[n for n,_ in rows])
for name,axs in rows:
    got={x.strip() for x in axs.split(',') if x.strip()}
    assert got <= {'propext','Quot.sound'},(name,got)
print('PASS exactly',len(rows),'R84 integration profiles')
