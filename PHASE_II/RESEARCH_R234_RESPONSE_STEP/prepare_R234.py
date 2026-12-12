from pathlib import Path
import re, sys, subprocess, tempfile
D=Path(__file__).resolve().parent
P=D.parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2];counts={'base':262,'core':306,'spectrum':340}
assert mode in counts
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);a=P/'RESEARCH_R231_GLOBAL_COMPLEX_SPECTRUM'
    subprocess.run([sys.executable,str(a/'prepare_R231.py'),str(t),'spectrum'],check=True)
    sources=[(t/'R231_Checked.lean').read_text(),(a/'R231C_EigenLines.lean').read_text()]
    names=(t/'ExpectedProfiles.txt').read_text().splitlines()
if mode!='base': sources.append((D/'R234_ResponseStepCore.lean').read_text())
if mode=='spectrum': sources.append((D/'R234_ResponseStepSpectrum.lean').read_text())
imports=[];body=[]
for src in sources:
    for line in src.splitlines():
        if line.startswith('import '):
            if line not in imports: imports.append(line)
        elif not line.startswith('#print axioms '): body.append(line)
for src in sources[1:]:
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical)\b',src)
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r23\w+)',src,re.M)]
assert len(names)==len(set(names))==counts[mode],len(names)
(out/'R234_Checked.lean').write_text('\n'.join(imports)+'\n\n'+'\n'.join(body)+'\n'+''.join(f'\n#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print(mode,len(names))
