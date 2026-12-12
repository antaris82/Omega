from pathlib import Path
import re,sys
D=Path(__file__).resolve().parent
mode=sys.argv[1]; out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
sets={'q':[D/'R228_ParametricCorrection.lean'],'density':[D/'R228_SectorFiniteDensity.lean'],'classification':[D.parent/'RESEARCH_R227_ANGLE_CLASSIFICATION/R227_AngleEndpoints.lean',D/'R228_SectorFiniteDensity.lean',D/'R228_FiniteBlocks.lean',D/'R228_P55Classification.lean']}
imports=[];body=[];names=[]
for path in sets[mode]:
 src=path.read_text();assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern)\b',src),path
 for line in src.splitlines():
  if line.startswith('import '):
   if line not in imports:imports.append(line)
  else:body.append(line)
 names.extend('LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r22[78]\w+)',src,re.M))
assert len(names)==len(set(names))=={'q':10,'density':11,'classification':58}[mode]
(out/'R228_Checked.lean').write_text('\n'.join(imports)+'\n\n'+'\n'.join(body)+'\n'+''.join(f'\n#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n');print(mode,len(names))
