import collections,csv,json,re,sys
from pathlib import Path
w,g,out=map(Path,sys.argv[1:4]); batches=int(sys.argv[4])
assert __debug__ and 2 <= batches <= 64
with (w/'tools/export/PROJECT_MODULES.tsv').open() as f:
    rows=list(csv.DictReader(f,delimiter='\t'))
modules=[r['module'] for r in rows]
assert modules and len(modules)==len(set(modules))
weights=collections.Counter()
with g.open() as f:
    for l in f:
        if l.startswith('N\t'):
            weights[l.split('\t',4)[2]]+=1
sets=[[] for _ in range(batches)]; loads=[0]*batches
for m in sorted(modules,key=lambda m:(-weights[m],m)):
    i=min(range(batches),key=lambda j:(loads[j],j))
    sets[i].append(m);loads[i]+=max(1,weights[m])
assert sorted(m for names in sets for m in names)==sorted(modules)
canonical=(w/'tools/export/ExportDeps_All.lean').read_text()
body=(w/'tools/PremiseIndexBody.lean.in').read_text()
rx=r'def exportProjectModules : Array Name := #\[.*?\n\]'
original=re.search(rx,canonical,re.S)
assert original
assert set(re.findall(r'`([A-Za-z_][\w.]*)',original[0]))==set(modules)
imports=canonical[:original.start()]
canonical_head,sep,_=canonical.partition('\ndef exportKindOf ')
assert sep
out.mkdir(parents=True,exist_ok=True)
manifest={}
for i,names in enumerate(sets):
    tag=f'{i+1:02d}'
    names=sorted(names)
    text='def exportProjectModules : Array Name := #[\n'+',\n'.join('  `'+m for m in names)+'\n]'
    ax,n=re.subn(rx,lambda _:text,canonical,count=1,flags=re.S);assert n==1 and ax.startswith(imports)
    pre,n=re.subn(rx,lambda _:text,canonical_head,count=1,flags=re.S);assert n==1 and pre.startswith(imports)
    (out/f'Axiom{tag}.lean').write_text(ax)
    (out/f'Premise{tag}.lean').write_text(pre+'\n'+body)
    manifest[tag]={'modules':names,'graph_node_weight':loads[i]}
(out/'SHARDS.json').write_text(json.dumps(manifest,indent=2)+'\n')
print(f'Prepared {batches} disjoint export filters, unchanged canonical import environment, exactly {len(modules)} modules.')
