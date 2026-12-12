import csv,re,sys,hashlib
from pathlib import Path
if not __debug__:raise SystemExit('Refusing optimized Python')
ROOT=Path(__file__).resolve().parents[2]
assert len(sys.argv)>=3 and re.fullmatch(r'Phase3_\d{4}',sys.argv[2])
phase=sys.argv[2];D=ROOT/'PHASE_III'/phase
rows=list(csv.DictReader((D/'CANDIDATE_INDEX.tsv').open(),delimiter='\t'));assert rows
assert len({r['declaration'] for r in rows})==len(rows)
mods=sorted({Path(r['file']).stem for r in rows});assert all(re.fullmatch(r'[A-Za-z][A-Za-z0-9_]*',m) for m in mods)
assert {r['file'] for r in rows}=={m+'.lean' for m in mods}
manifest={r['path']:r['sha256'] for r in csv.DictReader((ROOT/'CLEAN_MANIFEST.tsv').open(),delimiter='\t')}
for m in mods:
 p=D/(m+'.lean');data=p.read_bytes();assert hashlib.sha256(data).hexdigest()==manifest[str(p.relative_to(ROOT))]
 assert not re.search(r'\bif_(pos|neg)\b',data.decode()),('Deprecated conditional lemma',m)
 text=data.decode().splitlines();rr=[r for r in rows if r['file']==p.name]
 for r in rr:
  assert not r.get('sha256') or r['sha256']==hashlib.sha256(data).hexdigest()
  assert re.match(r'^\s*(theorem|def|abbrev|structure|inductive)\s+'+re.escape(r['declaration'].rsplit('.',1)[-1])+r'(?=\s|:|\(|$)',text[int(r['line'])-1])
 assert {r['declaration'] for r in rr}==set(re.findall(r'^#print axioms ([\w.]+)$',data.decode(),re.M))
if sys.argv[1]=='order':
 deps={m:set(re.findall(r'^import '+phase+r'\.(\w+)$',(D/(m+'.lean')).read_text(),re.M)) for m in mods};assert all(v<=set(mods) for v in deps.values())
 ordered=[]
 while deps:
  ready=sorted(k for k,v in deps.items() if not v);assert ready,'cycle'
  for k in ready:del deps[k];ordered.append(k)
  for v in deps.values():v.difference_update(ready)
 print('\n'.join(ordered))
elif sys.argv[1]=='audit':
 out=Path(sys.argv[3]);assert out.is_dir()
 for m in mods:
  s=(out/(m+'.log')).read_text();assert not re.search(r'\b(?:warning:|error[:(]|sorryAx|Classical\.choice|ofReduceBool|uses .sorry.)',s),m
  expected={r['declaration'] for r in rows if r['file']==m+'.lean'}
  matches=re.findall(r"^'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",s,re.M)
  assert len(matches)==len(expected) and {x[0] for x in matches}==expected,(m,matches)
  for name,_,ax in matches:assert set(filter(None,(a.strip() for a in ax.split(','))))<={'propext','Quot.sound'},(name,ax)
 print('PASS targeted axioms coverage:',len(rows))
else:raise SystemExit('Unknown mode')
