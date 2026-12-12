#!/usr/bin/env python3
from pathlib import Path
import re,sys
C=Path(__file__).resolve().parent
expected=re.findall(r'^#print axioms (\S+)$',(C/'R58_FullAxiomAudit.lean').read_text(),re.M)
assert len(expected)==18 and len(set(expected))==18
log=Path(sys.argv[1]).read_text(errors='replace')
for name in expected:
 m=re.search(r"'"+re.escape(name)+r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log)
 assert m,('MISSING QUERY',name)
 axioms=set(x.strip() for x in (m.group(1) or '').split(',') if x.strip())
 assert axioms<={'propext','Quot.sound'},(name,axioms)
assert not re.search(r'(?m)^(?:error:|warning:)',log)
assert 'sorryAx' not in log and 'Classical.choice' not in log
print('PASS R58 all 18 exact public theorem axiom profiles; no Classical.choice or sorryAx')
