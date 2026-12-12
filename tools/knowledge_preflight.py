#!/usr/bin/env python3
"""Search actual project source inventory and registered theorem types before a new research claim.
Each term is a case-insensitive regular expression; output is lexical evidence, not a kernel proof.
"""
import argparse, csv, hashlib, json, re
from pathlib import Path
ROOT = Path(__file__).resolve().parents[1]
parser=argparse.ArgumentParser(description=__doc__)
parser.add_argument('terms', nargs='+')
parser.add_argument('--output', type=Path)
args=parser.parse_args()
patterns=[re.compile(t,re.I) for t in args.terms]
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
idx=r['satzindex']; by_short={}
for name, record in idx.items():
    by_short.setdefault((record['modul'],name.split('.')[-1]),[]).append((name,record))
pat=re.compile(r'^\s*(?:(?:private|protected|noncomputable|public)\s+)*(theorem|lemma|def|abbrev|structure|inductive|class)\s+([\w.\u0080-\uffff]+)')
rows=[]; checked=0; term_counts=[0]*len(patterns)
for mod in r['modules']:
    p=ROOT/mod['p']; source=p.read_bytes(); checked+=1
    digest=hashlib.sha256(source).hexdigest()
    lines=source.decode().splitlines()
    for i,line in enumerate(lines):
        match=pat.match(line)
        if not match: continue
        kind,name=match.groups(); records=by_short.get((mod['m'],name.split('.')[-1]),[])
        text=' '.join([mod['m'],name]+[n+' '+t.get('typ','') for n,t in records])
        hits=[k for k,p in enumerate(patterns) if p.search(text)]
        if not hits: continue
        for k in hits: term_counts[k]+=1
        rows.append({'module':mod['m'],'source':mod['p'],'line':i+1,'name':name,'kind':kind,
                     'scope':mod.get('scope'),'module_status':mod.get('formal_status',mod.get('build_status','')),
                     'sha256':digest,'registered_names':[n for n,_ in records],
                     'registered_types':[t.get('typ','') for _,t in records], 'matched_terms':[args.terms[k] for k in hits]})
result={'kind':'LEXICAL_SOURCE_AND_REGISTERED_TYPE_SEARCH_NOT_KERNEL_CHECK','registry_sha256':hashlib.sha256((ROOT/'RESEARCH_REGISTRY.json').read_bytes()).hexdigest(),
        'modules_scanned':checked,'terms':dict(zip(args.terms,term_counts)),'hits':rows,
        'limitations':'No match is not proof of absence. Scope/status is copied from registry, not independently established. Read actual definitions and graph separately. Includes only registered modules.'}
if args.output: args.output.write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
else: print(json.dumps(result,ensure_ascii=False,indent=2))
