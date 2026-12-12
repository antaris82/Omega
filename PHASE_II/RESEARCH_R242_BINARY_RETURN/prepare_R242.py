from pathlib import Path
import re,sys,subprocess,tempfile
D=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
prior=D.parent/'RESEARCH_R241_Q_STAGE_BRIDGE'
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp)
    subprocess.run([sys.executable,'-B',str(prior/'prepare_R241.py'),str(t)],check=True)
    src=(t/'R241_Checked.lean').read_text()
    old=(t/'ExpectedProfiles.txt').read_text().splitlines()
assert len(old)==len(set(old))==13
imports=[l for l in src.splitlines() if l.startswith('import ')]
bodies=['\n'.join(l for l in src.splitlines() if not l.startswith(('import ','#print axioms ')))]
names=[]
for f in [prior/'R241C_QFormTail.lean',D/'R242_AncestorInput.lean',D/'R242_GaugeReturn.lean',D/'R242_QLiftBridge.lean',D/'R242_ReturnProfiles.lean']:
    new=f.read_text()
    if f.parent == D: assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical|Nat|Int|Rat|Fin)\b',new),f
    imports.extend(l for l in new.splitlines() if l.startswith('import ') and l not in imports)
    bodies.append('\n'.join(l for l in new.splitlines() if not l.startswith('import ')))
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r(?:241C|242)\w+)',new,re.M)]
assert len(names)==len(set(names))==73 and not set(names)&set(old)
(out/'R242_Checked.lean').write_text('\n'.join(imports)+'\n'+'\n'.join(bodies)+'\n'+''.join(f'#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print('R242 delta:',len(names),'profiles, 501 prior profiles not reprinted')
