#!/usr/bin/env python3
import pathlib,re,sys,json
D=pathlib.Path(__file__).resolve().parent
j=json.loads((D/'CANDIDATES.json').read_text())
for c in j['candidates']:
 f=pathlib.Path(sys.argv[1])/(c['id']+'.log');assert f.is_file(),f
 text=f.read_text(errors='replace')
 assert not re.search(r'(?:^|\n)(?:error:|warning:)|sorryAx|Classical.choice',text,re.I),(c['id'],'error or forbidden axiom')
 for name in c['public_theorems']:
  pat=r"'"+re.escape(name)+r"' (?:does not depend on any axioms|depends on axioms: \[([^\]]*)\])"
  match=re.search(pat,text)
  assert match,('MISSING_AX_QUERY',c['id'],name)
  ax=set(v.strip() for v in (match.group(1) or '').split(',') if v.strip())
  assert ax<={'propext','Quot.sound'},('DISALLOWED',name,ax)
 print('PASS',c['id'],len(c['public_theorems']),'new transitive axiom queries')
