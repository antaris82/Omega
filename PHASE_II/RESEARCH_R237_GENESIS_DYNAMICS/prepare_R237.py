from pathlib import Path
import re,sys,subprocess,tempfile
D=Path(__file__).resolve().parent
out=Path(sys.argv[1]);out.mkdir(parents=True,exist_ok=True)
mode=sys.argv[2]
M='DiscreteMotion';G=['Translation','CrossedSectors','HeightResponse'];S='SplitMotion';H='HalfStep'
MODES={'base':[],'motion':[M],'geometry':G,'split':[M,S],'half':[M,S,H],'all':[M,*G,S,H]}
COUNTS={'base':365,'motion':377,'geometry':384,'split':387,'half':395,'all':414}
with tempfile.TemporaryDirectory() as tmp:
    t=Path(tmp);a=D.parent/'RESEARCH_R236_RESPONSE_ORBIT'
    subprocess.run([sys.executable,str(a/'prepare_R236.py'),str(t),'orbit'],check=True)
    src=(t/'R236_Checked.lean').read_text(); names=(t/'ExpectedProfiles.txt').read_text().splitlines()
imports=[l for l in src.splitlines() if l.startswith('import ')]
bodies=['\n'.join(l for l in src.splitlines() if not l.startswith(('import ','#print axioms ')))]
for stem in MODES[mode]:
    new=(D/f'R237_{stem}.lean').read_text()
    assert not re.search(r'\b(?:sorry|admit|axiom|native_decide|implemented_by|extern|Classical|Nat|Int|Rat|Fin)\b',new)
    imports.extend(l for l in new.splitlines() if l.startswith('import ') and l not in imports)
    bodies.append('\n'.join(l for l in new.splitlines() if not l.startswith('import ')))
    names+=['LocalStar.Rootless.'+n for n in re.findall(r'^theorem (r237\w+)',new,re.M)]
assert len(names)==len(set(names))==COUNTS[mode],len(names)
(out/'R237_Checked.lean').write_text('\n'.join(imports)+'\n'+'\n'.join(bodies)+'\n'+''.join(f'#print axioms {n}\n' for n in names))
(out/'ExpectedProfiles.txt').write_text('\n'.join(names)+'\n')
print(mode,len(names))
