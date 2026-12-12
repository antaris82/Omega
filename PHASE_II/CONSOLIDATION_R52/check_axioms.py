#!/usr/bin/env python3
import pathlib,re,sys
x=pathlib.Path(sys.argv[1]).read_text()
expected=[s.strip().split(' ',2)[2] for s in pathlib.Path(__file__).with_name('R51AxiomAudit.lean').read_text().splitlines() if s.startswith('#print axioms ')]
assert len(expected)==12 and len(set(expected))==12
for name in expected:
    m=re.search(r"'"+re.escape(name)+r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",x)
    assert m,name
    if m.group(1):assert set(s.strip() for s in m.group(1).split(',') if s.strip()) <= {'propext','Quot.sound'},(name,m.group(1))
assert 'sorryAx' not in x and 'Classical.choice' not in x
print('PASS twelve audited R51 declarations, propext/Quot.sound or none')
