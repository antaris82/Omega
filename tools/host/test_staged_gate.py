#!/usr/bin/env python3
import csv,hashlib,subprocess,sys,json
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
assert __debug__
d=max(p.parent for p in (ROOT/'PHASE_III').glob('Phase3_*/CANDIDATE_INDEX.tsv'))
idx=d/'CANDIDATE_INDEX.tsv';stage=d/'STAGING.json';rs=list(csv.DictReader(idx.open(),delimiter='\t'));src=d/rs[0]['file'];manifest=ROOT/'CLEAN_MANIFEST.tsv'
original={p:p.read_bytes() for p in (idx,src,stage,manifest)}
def restore():
    for p,b in original.items():p.write_bytes(b)
def sha(p):return hashlib.sha256(p.read_bytes()).hexdigest()
def bind():
    paths={str(p.relative_to(ROOT)):sha(p) for p in (idx,src,stage) if p.exists()}
    manifest.write_text('\n'.join(line.split('\t')[0]+'\t'+paths[line.split('\t')[0]] if line.split('\t')[0] in paths else line for line in original[manifest].decode().splitlines())+'\n')
def run():return subprocess.run([sys.executable,'-B',str(ROOT/'tools/host/check_staged.py')],capture_output=True,text=True)
def reject(tag,reason=None):
    r=run();assert r.returncode!=0,(tag,r.stdout,r.stderr)
    if reason:assert reason in r.stderr,(tag,r.stderr)
    print('PASS '+tag,flush=True)
assert run().returncode==0
try:
    name=rs[0]['declaration'];idx.write_text(idx.read_text().replace(name+'\t',name+'_forged\t'));bind();reject('F: rehashed renamed current candidate rejected');restore()
    old=sha(src);src.write_text('import Mathlib\n'+src.read_text());new=sha(src)
    rows=list(csv.DictReader(idx.open(),delimiter='\t'))
    for row in rows:
        if row['file']==src.name:assert row['sha256']==old;row['sha256']=new;row['line']=str(int(row['line'])+1)
    with idx.open('w') as f:
        w=csv.DictWriter(f,fieldnames=rows[0].keys(),delimiter='\t',lineterminator='\n');w.writeheader();w.writerows(rows)
    bind();reject('G: rehashed foreign import rejected','forbidden import');restore()
    stage.unlink();reject('missing current staging plan','missing current staging plan');restore()
    p=json.loads(stage.read_text());p['extra']=True;stage.write_text(json.dumps(p));bind();reject('wrong staging schema','invalid staging schema');restore()
    p=json.loads(stage.read_text());p['integration_phases']=[];p['integration_named_targets']=0;stage.write_text(json.dumps(p));bind();reject('omitted unregistered phase','unregistered phase omitted')
finally:restore()
assert run().returncode==0
print('PASS restored source and index')
