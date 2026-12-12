#!/usr/bin/env python3
import re,sys
t=open(sys.argv[1]).read();required=['r86C_haarDist_nonneg','r86C_haarDist_square','r86C_haarDist_zero_iff','r86D_complexModulus_nonneg','r86D_complexModulus_square','r86D_upperCandidate_re_nonneg','r86D_upperCandidate_im_nonneg']
rows=re.findall(r"'LocalStar\.Rootless\.([^']+)' depends on axioms: \[([^\]]*)\]",t)
assert [n for n,_ in rows]==required,rows
assert all(set(x.strip() for x in a.split(',') if x.strip())<={'propext','Quot.sound'} for _,a in rows)
assert not any(x in t for x in ('error:','sorryAx','Classical.choice'))
print('PASS exactly 7 R86 candidate theorems')
