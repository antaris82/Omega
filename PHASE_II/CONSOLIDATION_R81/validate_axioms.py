#!/usr/bin/env python3
from pathlib import Path
import re,sys
p=Path(sys.argv[1]);s=p.read_text(); expected=(Path(__file__).parent/'EXPECTED_AXIOMS.txt').read_text().splitlines()
assert not re.search(r'^.*error:',s,re.M), 'Lean error'
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]$",s,re.M)
assert [n for n,_ in rows]==expected, ([n for n,_ in rows],expected)
for n,axioms in rows:
    a={x.strip() for x in axioms.split(',') if x.strip()}
    assert a.issubset({'propext','Quot.sound'}), (n,a)
print('PASS exactly',len(rows),'new source theorems, allowed axioms')
