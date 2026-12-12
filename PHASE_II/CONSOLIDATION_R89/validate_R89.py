#!/usr/bin/env python3
import re,sys
s=open(sys.argv[1]).read()
req=['r88C_metric_sq_threshold', 'r88C_metric_dyadic_threshold', 'r89C_converges_iff_metric', 'r89C_cauchy_of_metric', 'r89C_metric_of_cauchy', 'r89C_metric_complete_withRepresentatives', 'r89C_W_square', 'r89C_W_upperRoot']
assert 'error:' not in s,s[:1000]
rows=re.findall(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",s)
assert [n for n,a in rows]==req,(len(rows),[n for n,_ in rows])
for n,a in rows:
 assert set(filter(None, (x.strip() for x in a.split(',')))) <= {'propext','Quot.sound'},(n,a)
assert 'sorryAx' not in s and 'Classical.choice' not in s
print('PASS exactly',len(rows),'axiom profiles')
