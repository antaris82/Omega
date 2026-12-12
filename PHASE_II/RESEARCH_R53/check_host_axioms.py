#!/usr/bin/env python3
import pathlib,re,sys
src=pathlib.Path(sys.argv[1]).read_text(); log=pathlib.Path(sys.argv[2]).read_text()
names=re.findall(r'^#print axioms ([\w.]+)',src,re.M)
assert 'sorryAx' not in log and 'Classical.choice' not in log
for name in names:
 m=re.search("'"+re.escape(name)+"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])", log)
 assert m,name
 if m.group(1):assert set(x.strip() for x in m.group(1).split(',') if x.strip()) <= {'propext','Quot.sound'},(name,m.group(1))
print('PASS',len(names),'explicit new axiom profiles',sys.argv[1])
