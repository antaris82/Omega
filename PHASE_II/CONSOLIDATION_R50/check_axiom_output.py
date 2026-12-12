#!/usr/bin/env python3
import pathlib,re,sys
log=pathlib.Path(sys.argv[1]).read_text(errors="replace")
root=pathlib.Path(__file__).resolve().parent
expected=re.findall(r"^#print axioms (\S+)$",(root/"ConsolidatedAxiomAudit.lean").read_text(),re.M)
assert expected,"No declarations to audit"
pattern=r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])"
records={name:(msg,ax) for name,msg,ax in re.findall(pattern,log)}
assert set(expected)<=records.keys(),('Missing axiom lines',sorted(set(expected)-records.keys())[:20])
for name in expected:
 msg,axes=records[name]
 actual=set(x.strip() for x in axes.split(',') if x.strip())
 assert actual<={'propext','Quot.sound'},(name,sorted(actual))
assert not re.search(r"(^|\n)(error:|warning:|[A-Za-z0-9_./-]+\.lean:[0-9]+:[0-9]+: (error|warning))",log,re.I)
print('PASS',len(expected),'explicit transitive declarations axiom-audited')
