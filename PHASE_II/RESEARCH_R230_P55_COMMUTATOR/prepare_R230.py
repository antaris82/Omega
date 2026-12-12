from pathlib import Path
import re,sys
D=Path(__file__).resolve().parent
P=D.parent
mode=sys.argv[1];out=Path(sys.argv[2]);out.mkdir(parents=True,exist_ok=True)
assert mode in ('base','support','rotations')
base=P/'RESEARCH_R228_P55_CLASSIFICATION'
prev=P/'RESEARCH_R229_P55_SPECTRAL_CLASSIFICATION'
files=[P/'RESEARCH_R227_ANGLE_CLASSIFICATION/R227_AngleEndpoints.lean',base/'R228_SectorFiniteDensity.lean',base/'R228_FiniteBlocks.lean',base/'R228_P55Classification.lean',prev/'R229_SpectralProjectors.lean',prev/'R229_MiddleRank.lean',prev/'R229C_EigenspaceIff.lean']
if mode in ('support','rotations'):files.append(D/'R230_CommutatorSupport.lean')
if mode=='rotations':files.append(D/'R230_RotationBridge.lean')
imports=[];body=[];names=[]
for path in files:
    src=path.read_text()
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical)\b',src),path
    for line in src.splitlines():
        if line.startswith('import '):
            if line not in imports:imports.append(line)
        else:body.append(line)
    names.extend('LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r(?:22[789]|230)\w+)',src,re.M))
assert len(names)==len(set(names))=={'base':120,'support':151,'rotations':162}[mode]
(out/'R230_Checked.lean').write_text('\n'.join(imports)+'\n\n'+'\n'.join(body)+'\n'+''.join(f'\n#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n');print(mode,len(names))
