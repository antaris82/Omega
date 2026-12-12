#!/usr/bin/env python3
"""Independent linear-time check of the existing frozen-prefix/append contract.
The original validator is not modified and this does not replay cold archives.
"""
import collections, hashlib, json, sys
from pathlib import Path
R=Path(__file__).resolve().parents[2]
sys.path.insert(0,str(R/'PHASE_II'))
import verify_knowledge_delta_chain as v
assert __debug__
r=json.loads(v.REG.read_text()); cp=json.loads((R/v.CP).read_text()); index=json.loads((R/v.INDEX).read_text())['records']; records=v.records_of(r)
assert v.sha(R/v.CP)==v.CP_SHA
n=cp['links'];assert len(index)==len(records)>=n and len({x['key'] for x in index})==len(index)
assert [k for k,_ in records]==[x['key'] for x in index]
assert v.canon(index[:n])==cp['prefix_index_sha256'];assert v.canon(records[:n])==cp['prefix_registry_sha256']
for field,p in [('hostlogs_manifest_sha256','PHASE_II/HOSTLOGS_MANIFEST.tsv'),('baseline_chain_sha256','PHASE_II/BASELINE_CHAIN.tsv'),('cold_paths_sha256','PHASE_II/BEREINIGUNG_3.0060.tsv')]: assert v.sha(R/p)==cp[field]
cold={x['path']:x for x in v.rows(R/'PHASE_II/BEREINIGUNG_3.0060.tsv')}; ap=R/'PHASE_II/ARCHIV_INDEX.tsv'; assert v.digest(ap.read_bytes()[:cp['archive_index_prefix_bytes']])==cp['archive_index_prefix_sha256']; archived={(x['path'],x['sha256']) for x in v.rows(ap)}; logs={x['path']:x for x in v.rows(R/'PHASE_II/HOSTLOGS_MANIFEST.tsv')}
cur=v.GRAPH.read_bytes();pos=cp['graph_bytes']; prefix=cur[:pos]; running=hashlib.sha256(prefix); counter=lambda b:collections.Counter(l.split(b'\t',1)[0].decode() for l in b.splitlines()); cnt=counter(prefix)
assert running.hexdigest()==cp['graph_sha256'] and dict(cnt)==cp['counts'] and prefix.endswith(b'\n')
for i,((key,d),row) in enumerate(zip(records,index)):
    for kind in ('record','host_export','host_log'):
        p=row[kind+'_path'];h=row[kind+'_sha256'];assert d[kind+'_path']==p and d[kind+'_sha256']==h
        if kind=='host_log' and i<n:assert logs[p]['sha256']==h==cold[p]['sha256'] and logs[p]['zip_member']==row['zip_member'] and logs[p]['member_sha256']==row['host_export_sha256']
        elif (i<n or kind=='host_log') and not (R/p).is_file():assert (p,h) in archived
        else:assert v.sha(R/p)==h
    if i>=n:
        delta=(R/row['host_export_path']).read_bytes();assert running.hexdigest()==d['old_hash'];assert delta.endswith(b'\n') and cur[pos:pos+len(delta)]==delta;pos+=len(delta);running.update(delta);cnt.update(counter(delta));assert running.hexdigest()==d['new_hash'] and dict(cnt)==d['nodes']
        original=json.loads((R/row['record_path']).read_text());assert all(original[f]==d[f] for f in ('old_hash','new_hash','nodes'))
assert pos==len(cur) and running.hexdigest()==v.digest(cur);assert records[-1][1]['nodes']==dict(cnt)==dict(counter(cur));assert v.sha(R/v.INDEX)==r['knowledge_chain_archive_verification']['archive_index_sha256']
print('PASS independent incremental chain verification:',len(records),'links;',dict(cnt),'; original validator unchanged; cold payloads not replayed')
