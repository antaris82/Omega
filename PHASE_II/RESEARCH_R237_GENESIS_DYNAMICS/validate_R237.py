from pathlib import Path
import re,sys
out=Path(sys.argv[1]);mode=sys.argv[2];log=(out/'lean.log').read_text()
assert not any(s in log for s in ('error:','sorryAx','Classical.choice','admitAx','unknown constant')),log[-4000:]
rows=[]
for line in log.splitlines():
 m=re.fullmatch(r"'([\w.]+)' depends on axioms: \[([^]]*)\]",line.strip())
 if m:rows.append((m.group(1),set(x.strip() for x in m.group(2).split(',') if x.strip())));continue
 m=re.fullmatch(r"'([\w.]+)' does not depend on any axioms",line.strip())
 if m:rows.append((m.group(1),set()))
expected=(out/'ExpectedProfiles.txt').read_text().splitlines()
assert len(expected)=={'base':365,'motion':377,'geometry':384,'split':387,'half':395,'all':414}[mode]
assert [n for n,_ in rows]==expected,(rows,expected)
assert all(ax<={'propext','Quot.sound'} for _,ax in rows),rows
print(f'PASS {mode}: {len(rows)} permitted profiles')
