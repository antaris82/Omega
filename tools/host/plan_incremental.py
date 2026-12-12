#!/usr/bin/env python3
"""Conservative source delta against last release-audited snapshot. No kernel claims."""
import argparse, csv, hashlib, json, re, tomllib
from pathlib import Path
from collections import defaultdict, deque

ROOT = Path(__file__).resolve().parents[2]
AUDIT_PREFIXES = ('Audit.', 'ReleaseAudit.', 'LocalStarAudit.', 'ResearchAudit.')

def sha(p): return hashlib.sha256(p.read_bytes()).hexdigest()

def require(ok, message):
    if not ok: raise SystemExit(message)

def clean_hashes(root):
    p=root/'CLEAN_MANIFEST.tsv'
    with p.open() as f:
        rows=list(csv.DictReader(f,delimiter='\t'))
    expected={r['path']:r['sha256'] for r in rows}
    require(len(expected)==len(rows),'Duplicate clean manifest paths')
    excluded={'.lake','.git','__pycache__','CLEAN_HOST_LOGS'}
    actual={x.relative_to(root).as_posix():sha(x) for x in root.rglob('*') if x.is_file() and x!=p and not excluded.intersection(x.relative_to(root).parts)}
    require(actual==expected, 'Clean file inventory/hash mismatch: '+str([k for k in sorted(actual.keys()|expected.keys()) if actual.get(k)!=expected.get(k)][:10]))

def inventory(root):
    cfg = tomllib.loads((root/'lakefile.toml').read_text())
    default = set(cfg['defaultTargets'])
    libs = {x['name']: {k:v for k,v in x.items() if k != 'globs'} for x in cfg['lean_lib']}
    require(len(libs)==len(cfg['lean_lib']) and default <= libs.keys(), 'Invalid library inventory')
    mods = {}
    for lib in cfg['lean_lib']:
        for m in lib['globs']:
            require(re.fullmatch(r'[A-Za-z_][\w.]*', m) and m not in mods, f'Unsupported/duplicate module: {m}')
            p = (Path(lib['srcDir'])/Path(*m.split('.'))).with_suffix('.lean')
            require(not p.is_absolute() and '..' not in p.parts, f'Invalid path: {p}')
            mods[m] = {'source': p.as_posix(), 'sha256': sha(root/p), 'scope': 'DEFAULT' if lib['name'] in default else 'OPTIONAL', 'library': lib['name']}
    return cfg, libs, mods

def plan(root, base):
    cfg, libs, mods = inventory(root)
    require(base.get('baseline_kind') in {'FULL_RELEASE_HOST_CONFIRMED','INCREMENTAL_HOST_CONFIRMED'}, 'Baseline not host-confirmed')
    require(sha(root/'lake-manifest.json')==base['lake_manifest_sha256'], 'Dependency manifest changed: release/update required')
    require((root/'lean-toolchain').read_text().strip()==base['toolchain'], 'Toolchain changed: release/update required')
    require({k:v for k,v in cfg.items() if k not in ('defaultTargets','lean_lib')}==base['package_settings'], 'Package configuration changed: release/update required')
    require(all(libs.get(n)==v for n,v in base['libraries'].items()), 'Existing library settings changed/removed: release/update required')
    require(set(base['defaultTargets'])<=set(cfg['defaultTargets']), 'Default target removed: release/update required')
    require(set(base['modules'])<=set(mods), 'Module removed/renamed: release/update required')
    for n,v in base['modules'].items():
        require(mods[n]['source']==v['source'] and mods[n]['scope']==v['scope'] and mods[n]['library']==v['library'], f'Module moved or scope changed: {n}; release/update required')
    # Inventory must match the source export manifest; no stale module hashes accepted.
    rows = list(csv.DictReader((root/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
    require(len(rows)==len(mods) and {r['module'] for r in rows}==set(mods), 'Source export inventory stale')
    for r in rows:
        require(all(r[k]==mods[r['module']][k] for k in ('source','sha256','scope')), f'Stale source hash/scope: {r["module"]}')
    # Import graph comes from actual current sources, not from stale T/V exports.
    reverse = defaultdict(set)
    for m, info in mods.items():
        text = (root/info['source']).read_text()
        imports = re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b', text, re.M)
        require(set(imports)<=set(mods)|{'Lean','Init'}, f'Unregistered import in {m}: {set(imports)-set(mods)-{"Lean","Init"}}')
        for i in imports:
            if i in mods: reverse[i].add(m)
    changed = {n for n,v in mods.items() if n not in base['modules'] or base['modules'][n]['sha256']!=v['sha256']}
    affected=set(changed); todo=deque(changed)
    while todo:
        for n in reverse[todo.popleft()]:
            if n not in affected: affected.add(n); todo.append(n)
    optional=sorted({mods[n]['library'] for n in affected if mods[n]['scope']=='OPTIONAL'})
    math=sorted(n for n in affected if not n.startswith(AUDIT_PREFIXES))
    audits=sorted(affected-set(math))
    require(not (changed & set(audits)), 'Technical audit implementation changed: release/update required')
    return {'baseline':base['release'],'last_full_release':base['last_full_release'],'changed':sorted(changed),'affected':sorted(affected),'optional_libraries':optional,'math_audit':math,'technical_audits':audits,'scope':'source delta plus reverse import closure; no fresh global premise/T/V export'}

def emit(root, out, p, premises=False):
    out.mkdir(parents=True,exist_ok=True)
    (out/'PLAN.json').write_text(json.dumps(p,indent=2)+'\n')
    (out/'optional_libraries.txt').write_text(''.join(n+'\n' for n in p['optional_libraries']))
    (out/'math_modules.txt').write_text(''.join(n+'\n' for n in p['math_audit']))
    names=p['math_audit']
    if names:
        template=(root/'PHASE_III/Phase3_0004/MilestoneAudit.lean.in').read_text()
        template=re.sub(r'^import Phase3_.*\n','',template,flags=re.M)
        template=template.replace('import Lean\n','import Lean\n'+''.join('import '+n+'\n' for n in names),1)
        template=re.sub(r'def expectedModules : List Name := \[.*?\n\]', 'def expectedModules : List Name := [\n'+',\n'.join('  `'+n for n in names)+'\n]',template,count=1,flags=re.S)
        # Legacy module internals may be technical; impose the stronger Phase III
        # declaration-kind restrictions on Phase III only. Axiom restriction stays universal.
        start=template.index('    match ci with\n'); end=template.index('  let empty :=',start)
        block=template[start:end]
        template=template[:start]+'    if m.toString.startsWith "Phase3_" then\n'+''.join('  '+l+'\n' for l in block.splitlines())+template[end:]
        template=template.replace('PHASE3 MILESTONE FAIL-CLOSED','INCREMENTAL FAIL-CLOSED').replace('no other axioms, no unsafe/opaque/axiom declarations, no direct Classical references','no other axioms; strict declaration-kind checks for Phase III')
        (out/'IncrementalAudit.lean').write_text(template)
        if premises:
            # Keep canonical import order so generated constants have the same owning
            # module as the full exporter. Only selected modules undergo binder elaboration.
            exporter=(root/'tools/export/ExportDeps_All.lean').read_text()
            prefix,sep,_=exporter.partition('\ndef exportKindOf ')
            require(bool(sep),'Exporter prefix not found')
            prefix,n=re.subn(r'def exportProjectModules : Array Name := #\[.*?\n\]', 'def exportProjectModules : Array Name := #[\n'+',\n'.join('  `'+m for m in names)+'\n]',prefix,count=1,flags=re.S)
            require(n==1,'Module allowlist not found')
            (out/'DeltaPremiseIndex.lean').write_text(prefix+'\n'+(root/'tools/PremiseIndexBody.lean.in').read_text())
    print(f"Delta vs {p['baseline']}: {len(p['changed'])} changed/new, {len(p['affected'])} affected, {len(names)} mathematical audit modules, {len(p['optional_libraries'])} optional libraries")

if __name__=='__main__':
    a=argparse.ArgumentParser();a.add_argument('out',type=Path);a.add_argument('--premises',action='store_true');a.add_argument('--graph',action='store_true');a.add_argument('--baseline',type=Path,default=ROOT/'tools/host/BASELINE_3.0004.json'); args=a.parse_args()
    out=args.out.resolve();require(out!=ROOT and ROOT not in out.parents,'Output must be outside source tree')
    clean_hashes(ROOT)
    base=json.loads(args.baseline.read_text())
    p=plan(ROOT,base)
    p['baseline_sha256']=sha(args.baseline)
    p['premise_export_requested']=args.premises
    p['graph_export_requested']=args.graph
    cfg,libs,mods=inventory(ROOT)
    snapshot={'release':'incremental:'+sha(ROOT/'tools/export/PROJECT_MODULES.tsv')[:16], 'last_full_release':base['last_full_release'], 'baseline_kind':'PENDING_HOST_RUN', 'toolchain':base['toolchain'], 'lake_manifest_sha256':base['lake_manifest_sha256'], 'package_settings':base['package_settings'], 'libraries':libs, 'defaultTargets':cfg['defaultTargets'], 'modules':mods, 'parent_baseline_sha256':p['baseline_sha256']}
    emit(ROOT,out,p,args.premises)
    (out/'SOURCE_SNAPSHOT.json').write_text(json.dumps(snapshot,indent=2)+'\n')
