#!/usr/bin/env python3
import argparse, csv, hashlib, io, json, re, zipfile
from collections import Counter
from pathlib import Path
if not __debug__: raise RuntimeError('Assertions required')
ROOT=Path(__file__).resolve().parent.parent
GRAPH=ROOT/'PHASE_II/HAUPTFADEN_HILBERT_R79/CURRENT_KERNEL/graph.tsv'
REG=ROOT/'RESEARCH_REGISTRY.json'
CP='PHASE_II/CHAIN_CHECKPOINT_3.0058.json'
CP_SHA='64befae0346cac3005e7e6e29e417ae8a42ccc3ccc178ff328ee27dd7666e4ec'
INDEX='PHASE_II/KNOWLEDGE_CHAIN_ARCHIVES.json'
def digest(b):return hashlib.sha256(b).hexdigest()
def sha(p):return digest(p.read_bytes())
def canon(x):return digest(json.dumps(x,ensure_ascii=False,sort_keys=True,separators=(',',':')).encode())
def rows(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def records_of(r):
 return sorted(((k,v['knowledge_delta']) for k,v in r.items() if re.fullmatch(r'phase_iii_(?:incremental|integration)_3_\d{4}',k) and 'knowledge_delta' in v),key=lambda p:int(p[0].rsplit('_',1)[1]))
def check(r, graph_hash, counts, root=ROOT, graph=None):
 cp_path=root/CP;assert sha(cp_path)==CP_SHA,'checkpoint identity'
 cp=json.loads(cp_path.read_text()); rs=records_of(r); index=json.loads((root/INDEX).read_text())['records']; n=cp['links']
 assert len(rs)==len(index)>=n and len({x['key'] for x in index})==len(index),'archive coverage'
 assert [k for k,_ in rs]==[x['key'] for x in index],'registry/index order'
 assert canon(index[:n])==cp['prefix_index_sha256'],'checkpoint archive prefix'
 assert canon(rs[:n])==cp['prefix_registry_sha256'],'checkpoint registry prefix'
 for field,p in [('hostlogs_manifest_sha256','PHASE_II/HOSTLOGS_MANIFEST.tsv'),('baseline_chain_sha256','PHASE_II/BASELINE_CHAIN.tsv'),('cold_paths_sha256','PHASE_II/BEREINIGUNG_3.0060.tsv')]:assert sha(root/p)==cp[field],field
 cold={x['path']:x for x in rows(root/'PHASE_II/BEREINIGUNG_3.0060.tsv')}
 archive_path=root/'PHASE_II/ARCHIV_INDEX.tsv'
 assert digest(archive_path.read_bytes()[:cp['archive_index_prefix_bytes']])==cp['archive_index_prefix_sha256'],'archive index frozen prefix'
 archive_sizes={}
 for x in rows(archive_path):
  key=(x['path'],x['sha256']); size=int(x['size'])
  assert size>=0 and archive_sizes.get(key,size)==size,('archive size conflict',key)
  archive_sizes[key]=size
 archived=set(archive_sizes)
 log={x['path']:x for x in rows(root/'PHASE_II/HOSTLOGS_MANIFEST.tsv')}
 cur=GRAPH.read_bytes() if graph is None and root==ROOT else ((root/GRAPH.relative_to(ROOT)).read_bytes() if graph is None else graph)
 pos=cp['graph_bytes']; prefix=cur[:pos];assert digest(prefix)==cp['graph_sha256'],'checkpoint graph prefix'
 assert dict(Counter(l.split(b'\t',1)[0].decode() for l in prefix.splitlines()))==cp['counts'],'checkpoint counts'
 running=hashlib.sha256(prefix); running_counts=Counter(cp['counts'])
 # Historical exports may be exact slices of the cumulative graph. Their original
 # digests, byte lengths, parent/tip hashes and counts remain independently checked.
 for i,((key,d),row) in enumerate(zip(rs,index)):
  for kind in ('record','host_export','host_log'):
   p=row[kind+'_path'];h=row[kind+'_sha256'];assert d.get(kind+'_path')==p and d.get(kind+'_sha256')==h,('archive binding',key,kind)
   if kind=='host_log' and i<n:
    assert log[p]['sha256']==h==cold[p]['sha256'] and log[p]['zip_member']==row['zip_member'] and log[p]['member_sha256']==row['host_export_sha256'],('cold archive manifest',key)
   elif (i<n or kind in ('host_log','host_export')) and not (root/p).is_file():assert (p,h) in archived,('archived '+kind+' hash',key,p)
   else:assert sha(root/p)==h,('historical '+kind+' hash',key,p)
  if i>=n:
   p=row['host_export_path']; h=row['host_export_sha256']; path=root/p
   if path.is_file(): delta=path.read_bytes()
   else:
    assert (p,h) in archive_sizes,('missing archived export size',key,p)
    size=archive_sizes[p,h]; delta=cur[pos:pos+size]
    assert len(delta)==size,('truncated reconstructed export',key)
   assert digest(delta)==h,('export digest',key)
   assert running.hexdigest()==d['old_hash'],('broken append parent',key)
   assert cur[pos:pos+len(delta)]==delta,('delta not exact append',key);pos+=len(delta)
   running.update(delta);running_counts.update(l.split(b'\t',1)[0].decode() for l in delta.splitlines())
   assert running.hexdigest()==d['new_hash'],('broken append result',key)
   assert dict(running_counts)==d['nodes'],('delta counts',key)
   original=json.loads((root/row['record_path']).read_text());assert all(original[f]==d[f] for f in ('old_hash','new_hash','nodes'))
 assert pos==len(cur) and digest(cur)==graph_hash,'graph tip coverage'
 assert rs[-1][1]['nodes']==counts==dict(Counter(l.split(b'\t',1)[0].decode() for l in cur.splitlines())),'graph tip counts'
 assert sha(root/INDEX)==r['knowledge_chain_archive_verification']['archive_index_sha256'],'registry archive index hash'
 return rs

def deep(archive, root=ROOT):
 cp=json.loads((root/CP).read_text());assert sha(archive)==cp['cold_archive_sha256'],'cold archive hash'
 with zipfile.ZipFile(archive) as z:
  assert z.testzip() is None
  rr=rows(root/'PHASE_II/BEREINIGUNG_3.0060.tsv');assert z.read('PATHS.tsv')==(root/'PHASE_II/BEREINIGUNG_3.0060.tsv').read_bytes()
  for r in rr:assert digest(z.read(r['target']))==r['sha256'] and len(z.read(r['target']))==int(r['size']),r['path']
  for r in rows(root/'PHASE_II/HOSTLOGS_MANIFEST.tsv'):
   if r['zip_member']:
    with zipfile.ZipFile(io.BytesIO(z.read('objects/'+r['sha256']))) as h:assert digest(h.read(r['zip_member']))==r['member_sha256'],r['path']
  for r in rows(root/'PHASE_II/BASELINE_CHAIN.tsv'):
   b=json.loads(z.read('objects/'+r['sha256']));assert b.get('parent_baseline_sha256','')==r['parent_sha256'] and len(b.get('modules',{}))==int(r['modules']) and b.get('release','')==r['baseline_id'],r['path']
 print('PASS deep cold archive:',len(rr),'path records; historic host members and baselines verified')
def verify(archive=None):
 r=json.loads(REG.read_text());cur=GRAPH.read_bytes();counts=dict(Counter(l.split(b'\t',1)[0].decode() for l in cur.splitlines()));rs=check(r,digest(cur),counts,graph=cur)
 print('PASS checkpoint + exact graph append:',len(rs),'links; historic payloads manifest-bound (not opened in standard mode);',counts)
 if archive:deep(archive)
 return rs
if __name__=='__main__':
 p=argparse.ArgumentParser();p.add_argument('--deep',type=Path);a=p.parse_args();verify(a.deep)
