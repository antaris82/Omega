#!/usr/bin/env python3
from pathlib import Path
import re
here=Path(__file__).resolve().parent
inputs=['P55C_TraceDecayCriterion.lean','P55E_ExplicitBinaryTarget.lean',
        'P55F_P55Bridge.lean','P55G_BinaryVectorSource.lean']
imports=[]
bodies=[]
for name in inputs:
 s=(here/name).read_text()
 assert s.startswith('import ')
 for mod in re.findall(r'^import\s+([\w.]+)',s,re.M):
  if mod not in imports:imports.append(mod)
 start=s.index('open Energy')
 idx=s.index('\n',start)
 last=s.rindex('end Rootless')
 bodies.append(s[idx+1:last].strip())
names=['p55C_stageTrace_of_geometricSquareBound',
'p55C_ternarySectorStage_eq_of_geometricSquareBound',
'p55E_binaryAmplitude_balanced','p55E_binaryTarget_potential',
'p55F_mode_of_explicitBinaryEstimates','p55G_binaryVector_pinned']
source=(''.join('import '+n+'\n' for n in imports)+'\n'
        'open CSR CRing TField TOField ListOps TreeR\n\nnamespace LocalStar\nnamespace Rootless\n\nopen Energy FTree Ground\n\n'
        +'\n\n'.join(bodies)+'\n\nend Rootless\nend LocalStar\n\n'
        +'\n'.join('#print axioms LocalStar.Rootless.'+x for x in names)+'\n')
assert 'sorry' not in source and 'admit' not in source
for name in names:
 assert len(re.findall(r'^theorem '+name+r'\b',source,re.M))==1,name
p=here/'P55_R92_AllCandidates.lean';p.write_text(source)
(here/'P55_R92_ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print('GENERATED',p,'lines',source.count('\n'),'imports',len(imports),'theorems',len(names))
