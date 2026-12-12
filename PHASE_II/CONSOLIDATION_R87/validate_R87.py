#!/usr/bin/env python3
import re,sys
src=open(sys.argv[1]).read()
required=['r86C_haarDist_nonneg', 'r86C_haarDist_square', 'r86C_haarDist_zero_iff', 'r86D_complexModulus_nonneg', 'r86D_complexModulus_square', 'r86D_upperCandidate_re_nonneg', 'r86D_upperCandidate_im_nonneg', 'r87C_difference_swap', 'r87C_energy_neg', 'r87C_haarDist_comm', 'r87C_difference_chain', 'r87C_haarDist_triangle', 'r87C_absRe_le_modulus', 'r87C_upper_square', 'r87C_upper_root', 'r87C_lower_square', 'r87C_lower_root']
assert 'error:' not in src
rows=re.findall(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",src)
assert [n for n,_ in rows]==required,(len(rows),[n for n,_ in rows])
for n,a in rows:
  axioms={v.strip() for v in a.split(',') if v.strip()}
  assert axioms <= {'propext','Quot.sound'},(n,a)
assert 'sorryAx' not in src and 'Classical.choice' not in src
print('PASS exactly',len(rows),'R86/R87 merged profiles')
