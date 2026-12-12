#!/usr/bin/env python3
"""Source-migration validation, never a kernel check."""
from pathlib import Path
import hashlib,csv,json,re,tomllib,zipfile,argparse
D=Path(__file__).resolve().parent; R=D.parents[1]
sha=lambda b:hashlib.sha256(b).hexdigest()
rx=re.compile(r'^(?:(private|protected)\s+)?(?:noncomputable\s+)?(theorem|lemma|def|abbrev|structure|inductive|class|instance)\s+([A-Za-z_][\w.\']*)',re.M)
def code(s):
 out=[];i=0;depth=0
 while i<len(s):
  if s.startswith('/-',i): depth+=1;i+=2;out.append('  ');continue
  if depth and s.startswith('-/',i):depth-=1;i+=2;out.append('  ');continue
  if not depth and s.startswith('--',i):
   j=s.find('\n',i);j=len(s) if j<0 else j;out.append(' '*(j-i));i=j;continue
  out.append(s[i] if not depth or s[i]=='\n' else ' ');i+=1
 assert depth==0
 return ''.join(out)
def chunks(s):
 s=code(s);m=list(rx.finditer(s));d={}
 for j,x in enumerate(m):
  v=s[x.start():m[j+1].start() if j+1<len(m) else len(s)]
  v='\n'.join(l for l in v.splitlines() if not re.match(r'^(?:open |namespace |end(?:\s|$)|section(?:\s|$)|import |#print axioms |set_option )',l))
  d[x[3]]=''.join(re.sub(r'^private\s+','',v).split())
 return d

def main():
 p=argparse.ArgumentParser();p.add_argument('--baseline',type=Path);p.add_argument('--r252c',type=Path);a=p.parse_args()
 m=json.loads((D/'MIGRATION.json').read_text()); mods={x['module']:x for x in m['module_migrations']};assert len(mods)==84
 cfg=tomllib.loads((R/'lakefile.toml').read_text());lib=next(x for x in cfg['lean_lib'] if x['name']=='R253_SectorStructure');assert set(lib['globs'])==set(mods) and lib['name'] in cfg['defaultTargets']
 rows=list(csv.DictReader((D/'DECLARATIONS.tsv').open(),delimiter='\t'));assert len(rows)==m['source_declarations']==2163
 assert len({x['declaration'] for x in rows})==len(rows)
 expected=set((D/'EXPECTED_PUBLIC_THEOREMS.txt').read_text().splitlines());assert expected=={r['declaration'] for r in rows if r['kind']=='theorem' and r['visibility']=='public'} and len(expected)==1471
 ex=list(csv.DictReader((D/'PRIVATE_EXPORTS.tsv').open(),delimiter='\t'));assert len(ex)==49
 assert {x['name'] for x in ex}=={r['declaration'].split('.')[-1] for r in rows if r['old_visibility']=='private' and r['visibility']=='public'}
 old={};new={}
 for x in mods.values():
  b=(R/x['path']).read_bytes();assert sha(b)==x['sha256'],x['path'];s=b.decode();new.update(chunks(s));assert re.findall(r'^import (\S+)',s,re.M)==x['source_imports'];assert not re.search(r'\b(?:sorry|admit|native_decide|Classical|Nat|Int|Rat|Fin)\b',code(s)),x['path'];assert len(chunks(s))==x['declarations']
  for y in x['original_sources']:old[y['path']]=y['sha256']
 assert len(old)==82 and len(new)==2163
 for r in rows:
  line=(R/r['path']).read_text().splitlines()[int(r['line'])-1];match=rx.match(line);assert match and match[2]==r['kind'] and match[3]==r['declaration'].split('.')[-1],r
 assert sha((R/m['r221']['path']).read_bytes())==m['r221']['sha256']
 assert m['r221']['path'] not in {x['path'] for x in mods.values()}
 if a.baseline:
  assert a.r252c and sha(a.baseline.read_bytes())==m['base_zip_sha256'] and sha(a.r252c.read_bytes())==m['r252c_sha256']
  c={}
  with zipfile.ZipFile(a.baseline) as z:
   names={n.split('/',1)[1]:n for n in z.namelist() if '/' in n}
   for path,h in old.items():
    b=z.read(names[path]) if path in names else a.r252c.read_bytes();assert sha(b)==h,path;c.update(chunks(b.decode()))
  assert c==new,sorted(k for k in c.keys()|new.keys() if c.get(k)!=new.get(k))[:10]
  print('PASS baseline declaration parity (normalized source, not elaborated types):',len(c))
 print('PASS R253 source manifest:',len(mods),'modules;',len(rows),'declarations;',len(expected),'public theorems;',len(ex),'private exports')
if __name__=='__main__':main()
