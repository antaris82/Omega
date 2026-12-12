#!/usr/bin/env python3
import re,sys
s=open(sys.argv[1]).read()
rows=re.findall(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",s)
assert [x for x,_ in rows]==['r88C_metric_sq_threshold','r88C_metric_dyadic_threshold'],rows
assert all({t.strip() for t in a.split(',') if t.strip()}<={'propext','Quot.sound'} for _,a in rows)
assert 'error:' not in s and 'sorryAx' not in s and 'Classical.choice' not in s
print('PASS exactly 2 R88C candidate profiles')
