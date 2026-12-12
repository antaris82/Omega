#!/usr/bin/env python3
"""Read entire project Lean source and registry; lexical retrieval, not theorem discovery."""
from pathlib import Path
import re, json, hashlib, collections
ROOT=Path(__file__).resolve().parents[2]
OUT=Path(__file__).resolve().parent
r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text())
patterns={
 'ultrametric':['ultrametr','strong_triangle','prefix_threshold_trans'],
 'adic':['p-adic','p-adisch','q-adic','q-adisch','b-adic','2-adic','4-adic','2-adisch','4-adisch','padic','profinite','vladimirov','pearson–bellissard','pearson-bellissard','pearson bellissard'],
 'residue_arithmetic':['divmod','modulo','residue','restklass','valuation','adicval','digitevaluation','digit evaluation','inverse limit','inverse-limit']+[f'pb{i:02}' for i in range(2,15)],
 'carrier_bridges':['r181cylinderdistance','r165commonprefixdepth','r182regionalkernel','r186jumpkernel','omegacertifiedrayend','omegaforwardend','r57c_staromega_g173_offdiag','omega_no_primitive_cycle','raycauchymod','prefixcoherent','modlimit_converges','p3ak_limit_cylinder','p3ak_weighted_prefix'],
}
def hitcats(t):
 t=t.lower();return [k for k,terms in patterns.items() if any(term in t for term in terms)]
registered={m['p']:m['scope'] for m in r['modules']}; excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
files=[]; docs=[]; totals=collections.Counter(); counts=collections.Counter()
for p in sorted(ROOT.rglob('*')):
 if not p.is_file():continue
 rel=p.relative_to(ROOT).as_posix()
 if excluded.intersection(p.relative_to(ROOT).parts) or rel.startswith(str(OUT.relative_to(ROOT))+'/'):continue
 if p.suffix.lower() not in {'.lean','.md','.json','.tsv','.py','.txt','.jsonl'}:continue
 t=p.read_text(encoding='utf-8',errors='replace'); islean=p.suffix=='.lean';counts['lean_files' if islean else 'knowledge_text_files']+=1
 # Per-file match counts; per-line navigation for mathematical sources only.
 low=t.lower(); matches={k:sum(low.count(term) for term in terms) for k,terms in patterns.items()};matches={k:v for k,v in matches.items() if v}
 if not matches:continue
 row={'path':rel,'sha256':hashlib.sha256(p.read_bytes()).hexdigest(),'matches':matches}
 totals.update(matches)
 if islean:
  row['scope']=registered.get(rel,'OUTSIDE_LAKE');row['hits']=[{'line':i,'text':l[:600],'categories':hitcats(l)} for i,l in enumerate(t.splitlines(),1) if hitcats(l)];files.append(row)
 else:docs.append(row)
index=[]
for n,v in r['satzindex'].items():
 text=n+' '+v.get('typ','');hits=hitcats(text)
 if hits:index.append({'name':n,'module':v['modul'],'categories':hits})
result={'scope':'all accessible Lean files and text knowledge in patched source tree, excluding generated host caches, archive members and this output directory; registry theorem names and exported types checked separately; lexical coverage does not prove semantic absence','patterns':patterns,'counts':dict(counts,registered_lake_modules=len(registered),exported_theorem_records=len(r['satzindex']),matched_lean_files=len(files),matched_knowledge_files=len(docs),matched_theorem_records=len(index)),'total_matches':dict(totals),'source_hits':files,'knowledge_hits':docs,'theorem_hits':index}
(OUT/'ULTRAMETRIK_BESTANDSSUCHE.json').write_text(json.dumps(result,ensure_ascii=False,indent=2)+'\n')
print(result['counts'])
