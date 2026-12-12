from pathlib import Path
import re,sys,subprocess,tempfile
D=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2]
MODES={'base':[],'forms':['ReflectionFamily'],'all':['ReflectionFamily','HalfForm']}
COUNTS={'base':436,'forms':448,'all':449}
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);a=D.parent/'RESEARCH_R238_FORM_ORBIT'
    subprocess.run([sys.executable,str(a/'prepare_R238.py'),str(t),'all'],check=True)
    src=(t/'R238_Checked.lean').read_text(); names=(t/'ExpectedProfiles.txt').read_text().splitlines()
imports=[l for l in src.splitlines() if l.startswith('import ')]
bodies=['\n'.join(l for l in src.splitlines() if not l.startswith(('import ','#print axioms ')))]
for f in [a/'R238C_TernaryForm.lean']+[D/f'R239_{stem}.lean' for stem in MODES[mode]]:
    new=f.read_text()
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical|Nat|Int|Rat|Fin)\b',new)
    imports.extend(l for l in new.splitlines() if l.startswith('import ') and l not in imports)
    bodies.append('\n'.join(l for l in new.splitlines() if not l.startswith('import ')))
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r23[89]\w+)',new,re.M)]
assert len(names)==len(set(names))==COUNTS[mode],len(names)
(out/'R239_Checked.lean').write_text('\n'.join(imports)+'\n'+'\n'.join(bodies)+'\n'+''.join(f'#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print(mode,len(names))
