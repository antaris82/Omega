from pathlib import Path
import re, sys, subprocess, tempfile
D=Path(__file__).resolve().parent
P=D.parent
out=Path(sys.argv[1]); out.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2]; assert mode in ('base','spectrum')
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    a=P/'RESEARCH_R230_P55_COMMUTATOR'
    b=P/'RESEARCH_R226_P55_SPECTRAL_PROJECTORS'
    subprocess.run([sys.executable,str(a/'prepare_R230.py'),'rotations',str(t)],check=True)
    subprocess.run([sys.executable,str(b/'prepare_R226.py'),str(t/'R226.lean')],check=True)
    sources=[(t/'R230_Checked.lean').read_text(),(a/'R230C_KernelReduction.lean').read_text(),(t/'R226.lean').read_text()]
    names=(t/'ExpectedProfiles.txt').read_text().splitlines()
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r230C_\w+)',sources[1],re.M)]
    names+=(b/'R226_ExpectedProfiles.txt').read_text().splitlines()
    if mode=='spectrum':
        sources.append((D/'R231_GlobalComplexSpectrum.lean').read_text())
        names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r231_\w+)',sources[-1],re.M)]
imports=[]; body=[]
for src in sources:
    for line in src.splitlines():
        if line.startswith('import '):
            if line not in imports: imports.append(line)
        elif not line.startswith('#print axioms '): body.append(line)
assert len(names)==len(set(names))=={'base':209,'spectrum':256}[mode]
for src in sources[1:2]+sources[3:]:
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical)\b',src)
(out/'R231_Checked.lean').write_text('\n'.join(imports)+'\n\n'+'\n'.join(body)+'\n'+''.join(f'\n#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print(mode,len(names))
