#!/usr/bin/env python3
from pathlib import Path
import re,sys
s=Path(sys.argv[1]).read_text()
assert not re.search(r'^.*error:',s,re.M), 'Lean elaboration error'
expected=(Path(__file__).parent/'EXPECTED_THEOREMS.txt').read_text().splitlines()
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]$",s,re.M)
assert len(rows)==len(expected), (len(rows),len(expected))
assert [n for n,_ in rows]==expected, (rows,expected)
for name,raw in rows:
    got={x.strip() for x in raw.split(',') if x.strip()}
    assert got.issubset({'propext','Quot.sound'}), (name,got)
print('PASS exactly',len(expected),'new candidate profiles')
