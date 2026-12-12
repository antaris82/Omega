#!/usr/bin/env python3
import pathlib,re,sys
P=pathlib.Path(__file__).resolve().parent
expected=re.findall(r'^#print axioms (\S+)$',(P/'R55_24AxiomAudit.lean').read_text(),re.M)
assert len(expected)==24 and len(set(expected))==24
log=pathlib.Path(sys.argv[1]).read_text(errors='replace')
for name in expected:
 m=re.search(r"'"+re.escape(name)+r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])",log)
 assert m,('missing explicit result',name)
 if m.group(1):
  assert set(t.strip() for t in m.group(1).split(',') if t.strip())<= {'propext','Quot.sound'},(name,m.group(1))
assert not re.search(r'(?m)^(?:error:|warning:)',log)
assert 'sorryAx' not in log and 'Classical.choice' not in log
print('PASS R55 24 public theorems axiomchecked')
