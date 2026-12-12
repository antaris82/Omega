#!/usr/bin/env python3
from pathlib import Path
import json,re,sys
D=Path(__file__).resolve().parent
c=json.loads((D/'CANDIDATES.json').read_text())['candidates'][0]
log=Path(sys.argv[1]).read_text(errors='replace')
assert not re.search(r'(?m)^(?:error:|warning:)',log)
for t in c['theorems']:
 m=re.search(r"'"+re.escape(t)+r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log)
 assert m,('MISSING_QUERY',t)
 ax={x.strip() for x in (m.group(1) or '').split(',') if x.strip()}
 assert ax <= {'propext','Quot.sound'},('DISALLOWED_AXIOM',t,ax)
assert 'sorryAx' not in log and 'Classical.choice' not in log
print('PASS R57 7 exact theorem-axiom profiles (not a lake build)')
