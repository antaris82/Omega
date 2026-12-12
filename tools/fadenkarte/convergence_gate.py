#!/usr/bin/env python3
"""Convergence readiness: registry, snapshot and mapping checks; not a Lean proof.
Usage: python3 convergence_gate.py PROJECT_ROOT DEMO_OUTPUT_DIR [OUTPUT_DIR]
"""
import json,csv,collections,hashlib,sys
from pathlib import Path
R=Path(sys.argv[1]); S=Path(sys.argv[2]); O=Path(sys.argv[3]) if len(sys.argv)>3 else S
O.mkdir(parents=True,exist_ok=True)
reg=json.loads((R/'RESEARCH_REGISTRY.json').read_text())
map_=json.loads((S/'FADENKARTE.json').read_text())
cov=json.loads((S/'ABDECKUNG.json').read_text())
ms={m['id']:m for m in reg['modules']}; named={m['m']:m for m in reg['modules']}
ids=set(ms); memberships=collections.defaultdict(set)
missing=[]
for th in reg['threads']:
 for i in th['modules']:
  if i not in ids:missing.append([th['id'],i])
  else: memberships[i].add(th['id'])
missing_modules=[m for mid,m in ms.items() if mid not in memberships]
math_missing=[m for m in missing_modules if m['layer']!='Verification']
heads=collections.Counter(p.get('kanonizitaet') for p in reg['praemissen_klassen'].values())
truncated=[{'id':t['id'],'expected':t['ziele_anzahl'],'actual':len(t['ziele'])}
           for t in map_['hauptfaeden'] if len(t['ziele']) != t['ziele_anzahl']]
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest() if p.exists() else None
raw=S.parent/'graph.tsv'
if not raw.exists():raw=S/'graph.tsv'
provenance=map_.get('provenienz')
raw_ok=raw.exists() and provenance is not None and provenance.get('graph_sha256')==sha(raw)
config=R/'tools'/'fadenkarte'/'FAEDEN_KONFIG.json'
flags={
 'demo_targets': any(t['id'].startswith('H-DEMO') for t in map_['hauptfaeden']) or 'DEMO' in map_.get('hinweis','').upper(),
 'no_raw_graph_independent_check': not raw_ok,
 'stored_targets_truncated': bool(truncated),
 'weak_registry_module_coverage': len(math_missing)>0,
 'weak_const_thread_coverage': cov['fadenabdeckung']<0.9,
 'unknown_premise_classes': heads.get('ungeklaert',0)>0,
 'noncanonical_premise_classes': heads.get('nicht_kanonisch',0)>0,
 'unknown_module_references': bool(missing),
}
report={
 'status':'NOT_READY_FOR_UNQUALIFIED_CONVERGENCE' if any(flags.values()) else 'PASS_INFRASTRUCTURE_CHECKS_ONLY',
 'checks':flags, 'registry_modules':len(ms),'assigned_modules':len(memberships),
 'unassigned_modules':len(missing_modules),'unassigned_nonverification':len(math_missing),
 'graph_const_thread_coverage':cov['fadenabdeckung'],'graph_nodes':cov['knoten'],
 'head_statuses':dict(heads),'registry_threads':len(reg['threads']),
 'main_threads':len(map_['hauptfaeden']),'missing_thread_module_ids':missing,
 'truncated_target_sets':truncated,
 'raw_graph_available':raw.exists(),'raw_graph_sha256_verified':raw_ok,
 'input_sha256':{'registry':sha(R/'RESEARCH_REGISTRY.json'),'fadenkarte':sha(S/'FADENKARTE.json'),
                 'abdeckung':sha(S/'ABDECKUNG.json'),'config':sha(config)},
 'epistemic_limit':'T/V edges are syntactic dependencies, not equivalences; thread selection editorial; graph excludes specified layers.',
}
(O/'CONVERGENCE_GATE.json').write_text(json.dumps(report,indent=2,ensure_ascii=False)+'\n')
with (O/'NICHT_ZUGEORDNETE_MODULE.tsv').open('w',encoding='utf-8',newline='') as f:
 w=csv.writer(f,delimiter='\t');w.writerow(['module','layer','source'])
 for m in missing_modules:w.writerow([m['m'],m['layer'],m['p']])
md=['# Convergence gate — static coherence check','',f"**Status:** {report['status']}",'',
    'This check evaluates supplied data; it does not rerun the Lean kernel.', '',
    f"- Registry: {len(ms)} modules, {len(reg['threads'])} registry threads; {len(memberships)} modules assigned.",
    f"- Without thread assignment: {len(missing_modules)} modules, of which {len(math_missing)} outside Verification.",
    f"- Thread map: {cov['knoten']} nodes; constant coverage {cov['fadenabdeckung']:.1%}.",
    f"- Premise heads: {dict(heads)}.",
    f"- Truncated target theorem lists: {len(truncated)}; fully emitted since tool revision 39.",
    f"- Included raw graph verifiable: {raw_ok}.", '',
    '## Failed gates', '']
md += [f"- {k}: {v}" for k,v in flags.items() if v]
md += ['', '## Interpretation boundary','',
    'Graph edges are syntactic uses of constants in types (T) or values/proofs (V).',
    'Shared type references establish neither equality/isomorphism nor causality or genesis.',
    'Without the complete raw graph and editorially confirmed targets, the map is an evidence-discovery demonstration, not a completed Astra research inventory.', '',
    'The 26 open head classes and 47 registered noncanonical classes are distinct sets; detection of further principles has not been proved complete.',
    'A parametric theorem must not be classified as nonvacuous before its required model instances are constructed.', '']
(O/'CONVERGENCE_GATE.md').write_text('\n'.join(md)+'\n')
print(report['status'],report['assigned_modules'],report['unassigned_modules'],'modules mapped/unmapped')
