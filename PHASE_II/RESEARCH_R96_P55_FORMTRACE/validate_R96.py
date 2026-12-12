#!/usr/bin/env python3
from pathlib import Path
import sys
assert len(sys.argv)==2
s=Path(sys.argv[1]).read_text()
assert 'error:' not in s
assert not any(x in s for x in ['sorryAx','Classical.choice','admitAx'])
assert s.count("'LocalStar.Rootless.p55I_ternary_word_split' ")==1
assert ("'LocalStar.Rootless.p55I_ternary_word_split' does not depend on any axioms" in s or
 "'LocalStar.Rootless.p55I_ternary_word_split' depends on axioms: [Quot.sound]" in s or
 "'LocalStar.Rootless.p55I_ternary_word_split' depends on axioms: [propext, Quot.sound]" in s)
print('PASS exactly one word-split axiom profile')
