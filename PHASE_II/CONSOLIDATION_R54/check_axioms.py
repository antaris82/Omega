#!/usr/bin/env python3
from pathlib import Path
import re,sys
K=Path(__file__).resolve().parent
source=(K/'R53_CombinedAxiomAudit.lean').read_text()
expected=re.findall(r'^#print axioms (\S+)$',source,re.M)
assert len(expected)==12 and len(set(expected))==12
log=Path(sys.argv[1]).read_text(errors='replace')
for name in expected:
 pattern=r"'"+re.escape(name)+r"' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])"
 m=re.search(pattern,log)
 assert m,('R53/R53C missing axiom report',name)
 actual=set(x.strip() for x in (m.group(2) or '').split(',') if x.strip())
 assert actual<={'propext','Quot.sound'},(name,actual)
assert not re.search(r'(?m)^(?:error:|warning:)',log)
assert 'sorryAx' not in log and 'Classical.choice' not in log
print('PASS R53 hostcombined: 12 exact axiom queries, no disallowed axioms')
