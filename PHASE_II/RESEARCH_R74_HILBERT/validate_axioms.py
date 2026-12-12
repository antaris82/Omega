#!/usr/bin/env python3
import pathlib,re,sys,json
s=pathlib.Path(sys.argv[1]).read_text()
exp=(pathlib.Path(__file__).parent/'EXPECTED_THEOREMS.txt').read_text().splitlines()
rows=re.findall(r"^'([^']+)' depends on axioms: \[([^\]]*)\]$",s,re.M)
assert len(rows)==len(exp)==5,(len(rows),len(exp))
assert [x[0] for x in rows]==exp,rows
for name,axioms in rows:
    got={x.strip() for x in axioms.split(',') if x.strip()}
    assert got.issubset({'propext','Quot.sound'}),(name,got)
print('PASS exactly 5 new R74 profiles; only propext / Quot.sound allowed')
