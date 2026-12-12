from pathlib import Path
import re, sys, subprocess, tempfile
D=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2];assert mode in ('base','nonperiodic')
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp); a=D.parent/'RESEARCH_R234_RESPONSE_STEP'
    subprocess.run([sys.executable,str(a/'prepare_R234.py'),str(t),'spectrum'],check=True)
    src=(t/'R234_Checked.lean').read_text(); names=(t/'ExpectedProfiles.txt').read_text().splitlines()
if mode=='nonperiodic':
    new=(D/'R235_ResponseNonperiodic.lean').read_text()
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical)\b',new)
    imports=[l for l in new.splitlines() if l.startswith('import ') and l not in src.splitlines()]
    src='\n'.join(imports)+'\n'+ '\n'.join(l for l in src.splitlines() if not l.startswith('#print axioms '))+'\n'+'\n'.join(l for l in new.splitlines() if not l.startswith('import '))+'\n'
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r235\w+)',new,re.M)]
    src+='\n'+''.join(f'#print axioms {n}\n' for n in names)
assert len(names)==len(set(names))=={'base':340,'nonperiodic':361}[mode],len(names)
(out/'R235_Checked.lean').write_text(src)
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print(mode,len(names))
