import csv, hashlib, json, re, sys, tomllib
from pathlib import Path
w,g,out=map(Path,sys.argv[1:]);sys.setrecursionlimit(10000)
def tab(p):
    with p.open() as f:return list(csv.DictReader(f,delimiter='\t'))
def sha(p):
    with p.open('rb') as f:return hashlib.file_digest(f,'sha256').hexdigest()
original=w/'RESEARCH_REGISTRY.json';r=json.loads(original.read_text())
old={x['m']:x for x in r['modules']};ids={m:x['id'] for m,x in old.items()}
assert len(old)==len(r['modules'])==len(set(ids.values()))==2340
rows=tab(w/'tools/export/PROJECT_MODULES.tsv'); manifest={x['module']:x for x in rows}
assert len(rows)==len(manifest)==2457 and old.keys()<=manifest.keys()
cfg=tomllib.loads((w/'lakefile.toml').read_text())
libs={m:lib['name'] for lib in cfg['lean_lib'] for m in lib['globs']}
assert len(cfg['lean_lib'])==263 and libs.keys()==manifest.keys()
diff=tab(w/'CHECKPOINT/REGISTRY_RECONCILIATION.tsv')
new=set(manifest)-set(old)
assert len(diff)==len(new)==117 and {x['module'] for x in diff}==new
for x in diff:
    m=manifest[x['module']];assert (x['source'],x['host_sha256'])==(m['source'],m['sha256'])
for i,m in enumerate(sorted(new),max(ids.values())+1):ids[m]=i
graph={}
with (g/'graph.tsv').open() as f:
    for l in f:
        if l.startswith('N\t'):
            p=l.rstrip('\n').split('\t');assert len(p)==5 and p[1] not in graph
            graph[p[1]]=(p[2],p[3])
assert len(graph)==37246
source_deps={}; external={}; bodies={}
for m,row in manifest.items():
    p=w/row['source'];assert sha(p)==row['sha256']
    assert (w/'.lake/build/lib/lean'/Path(*m.split('.')).with_suffix('.olean')).is_file()
    body=p.read_text();bodies[m]=body if m in new else ''
    ds=set(re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b',body,re.M))
    assert ds<=set(manifest)|{'Lean','Init'},(m,ds-set(manifest))
    source_deps[m]=ds&set(manifest)
    for x in ds-set(manifest):external[x]=external.get(x,0)+1
    if m in old:
        assert old[m]['p']==row['source'] and old[m]['lib']==libs[m]
        assert set(old[m]['deps'])=={ids[d] for d in source_deps[m]},m
depths={}; visiting=set()
def depth(m):
    if m not in depths:
        assert m not in visiting,('import cycle',m)
        visiting.add(m);depths[m]=1+max((depth(d) for d in source_deps[m]),default=-1);visiting.remove(m)
    return depths[m]
base_theorems=len(r['satzindex'])
for m in sorted(new):
    row=manifest[m];p=w/row['source'];assert row['source'].startswith('PHASE_III/')
    anchors=[]
    for a in tab(p.parent/'CANDIDATE_INDEX.tsv'):
        if a['file']!=p.name: continue
        decl=a['declaration'];line=int(a['line'])
        assert a['sha256']==row['sha256'] and graph[decl][0]==m
        kind={'thm':'theorem','ind':'inductive'}.get(graph[decl][1],graph[decl][1])
        name=decl.rsplit('.',1)[-1]
        assert re.search(r'\b'+re.escape(name)+r'(?![\w\x27])',bodies[m].splitlines()[line-1]),(m,decl,line)
        anchors.append([kind,name,line])
    assert anchors
    r['modules'].append(dict(id=ids[m],m=m,p=row['source'],lib=libs[m],scope='D' if row['scope']=='DEFAULT' else 'O',
        layer='Interfaces',decl=len(anchors),topic=f'Phase III: {p.stem}',anchors=anchors,
        formal_scope='Mechanical module registry reconciliation against checked sources and fresh host graph.',
        formal_status='HOST_CONFIRMED_PRODUCTIVE',build_status='HOST_CONFIRMED_PRODUCTIVE',
        kanonizitaet='ungeklaert',premise_coverage='Global export pending',premise_ids=[],
        review='No semantic promotion from compilation.',source_sha256_rev31=row['sha256'],
        deps=sorted(ids[d] for d in source_deps[m]),depth=depth(m),satzindex_statuszahlen={}))
assert len(r['modules'])==2457 and len(r['satzindex'])==base_theorems
r['meta']['coverage'].update(lake_modules=len(manifest),libraries=len(cfg['lean_lib']),
    default=sum(x['scope']=='DEFAULT' for x in manifest.values()),optional=sum(x['scope']=='OPTIONAL' for x in manifest.values()),
    internal_import_edges=sum(map(len,source_deps.values())),max_import_depth=max(depth(m) for m in manifest),external_import_names=external)
r['meta']['release_reconciliation_0199r']={'phase':'MODULE_CENSUS_COMPLETE_GLOBAL_BINDERS_PENDING',
    'old_registry_sha256':sha(original),'module_manifest_sha256':sha(w/'tools/export/PROJECT_MODULES.tsv'),
    'actual_graph_sha256':sha(g/'graph.tsv'),'added_modules':len(new),'preserved_theorem_records':base_theorems}
with out.open('w') as f:json.dump(r,f,ensure_ascii=False,indent=2);f.write('\n')
print(f'PASS structural global registry: {len(manifest)} exact native modules, {len(new)} additions, {len(old)} old module IDs preserved; {base_theorems} old theorem records unchanged.')
