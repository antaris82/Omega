#!/usr/bin/env python3
"""Host step: export binder kinds, conclusion and kernel axioms of every declaration
named in NARRATIVE_BLOCKS.json directly from the built Lean environment.

Writes DECL_FACTS.json next to this script. The Lean helper file is written to a
temporary directory outside the project. Requires the existing .lake build (no rebuild).
Usage:  python3 -B PHASE_II/MATHEMATICAL_NARRATIVES_REV44/export_decl_facts.py
"""
import hashlib, json, pathlib, subprocess, sys, tempfile
ROOT=pathlib.Path(__file__).resolve().parents[2]
HERE=pathlib.Path(__file__).resolve().parent
sha=lambda b:hashlib.sha256(b).hexdigest()
LEAN_META='''import Lean
{imports}
open Lean Meta Elab Command

def cnnaFacts (n : Name) : MetaM Unit := do
  let ci ← getConstInfo n
  let axs ← Lean.collectAxioms n
  IO.println s!"DECL\\t{{n}}"
  IO.println s!"AXIOMS\\t{{n}}\\t{{String.intercalate "," (axs.toList.map toString)}}"
  forallTelescope ci.type fun xs body => do
    let mut i := 0
    for x in xs do
      i := i + 1
      let d ← x.fvarId!.getDecl
      let k := if (← isProp d.type) then "hyp" else if d.binderInfo.isInstImplicit then "inst" else "data"
      let ty := toString (← ppExpr d.type)
      IO.println s!"BINDER\\t{{n}}\\t{{i}}\\t{{d.userName}}\\t{{k}}\\t{{ty.replace "\\n" " "}}"
    let c := toString (← ppExpr body)
    IO.println s!"CONCL\\t{{n}}\\t{{c.replace "\\n" " "}}"
'''
def main():
    registry=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text(encoding='utf-8'))
    blocks=json.loads((HERE/'NARRATIVE_BLOCKS.json').read_text(encoding='utf-8'))
    decls={}
    for b in blocks:
        for d in b['declarations']:
            t=registry['satzindex'].get(d['name'])
            if t is None: sys.exit('Missing declaration in registry: '+d['name'])
            decls[d['name']]=(t['modul'],d['source_path'])
    imports='\n'.join(f'import {m}' for m in sorted({m for m,_ in decls.values()}))
    body=LEAN_META.format(imports=imports)+''.join(f'run_meta cnnaFacts `{n}\n' for n in sorted(decls))
    with tempfile.TemporaryDirectory(prefix='cnna_declfacts_') as tmp:
        f=pathlib.Path(tmp)/'DeclFacts.lean'; f.write_text(body,encoding='utf-8')
        r=subprocess.run(['lake','env','lean',str(f)],cwd=ROOT,capture_output=True,text=True)
    if r.returncode!=0: sys.exit('Lean export failed:\n'+r.stdout+r.stderr)
    facts={n:{'binders':[],'axioms':None,'conclusion':None} for n in decls}
    for ln in r.stdout.splitlines():
        p=ln.split('\t')
        if p[0]=='AXIOMS': facts[p[1]]['axioms']=sorted(x for x in p[2].split(',') if x)
        elif p[0]=='BINDER': facts[p[1]]['binders'].append({'position':int(p[2]),'binder':p[3],'kind':p[4],'type':p[5]})
        elif p[0]=='CONCL': facts[p[1]]['conclusion']=p[2]
    for n,(m,src) in decls.items():
        if facts[n]['axioms'] is None or facts[n]['conclusion'] is None: sys.exit('Incomplete export for '+n)
        facts[n]['module']=m; facts[n]['source_path']=src
        facts[n]['source_sha256']=sha((ROOT/src).read_bytes())
        hyp=[b['binder'] for b in facts[n]['binders'] if b['kind'] in ('hyp','inst')]
        dat=[b['binder'] for b in facts[n]['binders'] if b['kind']=='data']
        facts[n]['quantifier_pattern']=f"∀ {' '.join(dat)} | Hypothesen: {', '.join(hyp) or '—'} ⊢ {facts[n]['conclusion']}"
    out={'schema':'cnna.decl-facts.v1',
         'toolchain':(ROOT/'lean-toolchain').read_text().strip() if (ROOT/'lean-toolchain').exists() else 'unknown',
         'method':'Lean.Meta.forallTelescope over the elaborated type; binder kind = hyp if the binder type is a proposition, inst for instance-implicit binders (typeclass assumptions), else data; axioms = Lean.collectAxioms',
         'declarations':facts}
    (HERE/'DECL_FACTS.json').write_text(json.dumps(out,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
    print(f'PASS exported facts for {len(facts)} declarations')
if __name__=='__main__': main()
