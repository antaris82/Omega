#!/usr/bin/env python3
import re,sys
s=open(sys.argv[1]).read()
req=['r90C_W_eq_G572', 'r90C_W_J_closed', 'r90C_W_J_square_on_span', 'r90C_W_coeff_unique', 'r90C_mode_unitFrame', 'r90C_mode_rotation_comp']
assert 'error:' not in s,s[:1000]
rows=re.findall(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",s)
assert [n for n,a in rows]==req,(len(rows),[n for n,_ in rows])
for n,a in rows:
 assert set(filter(None, (x.strip() for x in a.split(',')))) <= {'propext','Quot.sound'},(n,a)
assert 'sorryAx' not in s and 'Classical.choice' not in s
print('PASS exactly',len(rows),'axiom profiles')
