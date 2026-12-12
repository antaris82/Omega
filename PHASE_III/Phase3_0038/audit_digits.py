#!/usr/bin/env python3
"""Reproducible lexical search on the immutable full 3.0037 input archive, not its mutable projection."""
import sys, zipfile, re, json, hashlib, collections
from pathlib import Path
src=Path(sys.argv[1]);out=Path(sys.argv[2]);sha=lambda b:hashlib.sha256(b).hexdigest()
patterns={
 'adic':r'(?i)ultrametr|p.adic|q.adic|2.adic|4.adic|vladimirov|profinite|residue|restklass|valuation|inverse.limit|divmod|euclid|remainder|modulo|divisib|teilbar',
 'digit':r'(?i)digit|psum|encode|decode|carry|übertrag|ziffer',
 'arithmetic_reuse':r'(?i)quotN|quotZ|findQ|firstTrue|DvdN|CoprimeN|bezout|bézout|divides|normPair|absN_mul_ofN|division',
 'bridge':r'(?i)prefixAt|decAgree|CommonPrefixDepth|CylinderDistance|coherentLimit|CSeq|arity_modulus|limit_cylinder|first.diff',
}
rx={k:v.removeprefix('(?i)').lower().replace('.','-').split('|') for k,v in patterns.items()}; decl=re.compile(r'^\s*(?:(?:private|protected|noncomputable|public)\s+)*(?:theorem|lemma|def|abbrev|structure|class|inductive|instance)\s+')
rows=[]; docs=[]; manifest={}; counts=collections.Counter();records=[]
with zipfile.ZipFile(src) as z:
 assert z.testzip() is None
 prefix=z.namelist()[0].split('/')[0]+'/'
 r=json.loads(z.read(prefix+'RESEARCH_REGISTRY.json')); scope={m['p']:m['scope'] for m in r['modules']}
 for name in sorted(z.namelist()):
  if name.endswith('/') or Path(name).suffix.lower() not in {'.lean','.md','.json','.tsv','.py','.txt','.jsonl'}:continue
  rel=name[len(prefix):]; data=z.read(name);manifest[rel]=sha(data);text=data.decode('utf-8',errors='replace');lean=rel.endswith('.lean');counts['lean_files' if lean else 'knowledge_files']+=1
  low=text.lower();cats={k:sum(low.count(term) for term in v) for k,v in rx.items()}; cats={k:v for k,v in cats.items() if v}
  if not cats:continue
  row={'path':rel,'sha256':manifest[rel],'matches':cats}
  if lean:
   row['scope']=scope.get(rel,'OUTSIDE_LAKE');row['declaration_line_hits']=[{'line':i,'text':l[:800],'categories':[k for k,v in rx.items() if any(term in l.lower() for term in v)]} for i,l in enumerate(text.splitlines(),1) if decl.match(l) and any(term in l.lower() for v in rx.values() for term in v)];rows.append(row)
  else:docs.append(row)
 for n,v in r['satzindex'].items():
  cats=[k for k,p in rx.items() if any(term in (n+' '+v.get('typ','')).lower() for term in p)]
  if cats:records.append(dict(name=n,module=v['modul'],categories=cats))
result=dict(source_archive=src.name,source_archive_sha256=sha(src.read_bytes()),scope='immutable input before consolidation; all Lean and textual knowledge in archive, including generated files; inner ZIPs not expanded; lexical not semantic completeness',patterns=rx,counts=dict(counts,registered_modules=len(scope),exported_theorems=len(r['satzindex']),matched_lean=len(rows),matched_knowledge=len(docs),matched_theorems=len(records)),input_sha256=manifest,source_hits=rows,knowledge_hits=docs,theorem_hits=records)
out.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n');print(result['counts'])
