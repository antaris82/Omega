#!/usr/bin/env python3
"""Verify actual HOST_0200 exports, source/log bindings and registry coverage. No new kernel run."""
from pathlib import Path
import collections,csv,hashlib,json,re,subprocess,sys,zipfile,tempfile
assert __debug__
W=Path(__file__).resolve().parents[1];E=W/'CURRENT_RELEASE_EVIDENCE';H=W/'RECOVERY_EVIDENCE/HOST_0200'
sys.path[:0]=[str(W/'tools/host'),str(W/'tools')]
from plan_incremental import inventory,plan,sha
from premise_index import read_export
load=lambda p:json.loads(p.read_text())
def table(p):return list(csv.DictReader(p.open(),delimiter='\t'))
def digest(b):return hashlib.sha256(b).hexdigest()
def verify():
 s=load(E/'STATUS.json');r=load(W/'RESEARCH_REGISTRY.json');assert s==r['current_release_0200']==load(W/'CHECKPOINT/STATUS.json')
 base=load(H/'HOST_BASELINE.json');cfg,libs,mods=inventory(W);assert sha(H/'HOST_BASELINE.json')==s['host_baseline_sha256']
 assert mods==base['modules'] and libs==base['libraries'] and cfg['defaultTargets']==base['defaultTargets'] and len(mods)==2463 and not plan(W,base)['changed'];assert sha(W/'tools/export/PROJECT_MODULES.tsv')==s['source_basis_manifest_sha256']
 old=load(W/'RECOVERY_EVIDENCE/HOST_0199R/run/integration/HOST_BASELINE.json');delta=set(mods)-set(old['modules']);assert len(delta)==6 and all(mods[n]==v for n,v in old['modules'].items()) and set(plan(W,old)['changed'])==delta
 ms={m['m']:m for m in r['modules']};assert len(ms)==len(r['modules'])==2463 and ms.keys()==mods.keys() and len({m['id'] for m in ms.values()})==2463
 for n,m in ms.items():
  p=mods[n];assert m['p']==p['source'] and m['lib']==p['library'] and m.get('current_source_sha256_0200',m.get('current_source_sha256_0199r'))==p['sha256']
  ds=set(re.findall(r'^(?:public\s+|private\s+)?import\s+([A-Za-z_][\w.]*)\b',(W/m['p']).read_text(),re.M));assert ds<=ms.keys()|{'Lean','Init'} and set(m['deps'])=={ms[d]['id'] for d in ds&ms.keys()},n
 print('PASS 2463 current host source bindings, exact six-module delta and registry import graph',flush=True)
 # Keep all original host manifests and exact per-endpoint source/log attestations.
 for name in ('HOST_0199R','HOST_0198a'):
  root=W/'RECOVERY_EVIDENCE'/name
  for l in (root/'SHA256SUMS_ALL').read_text().splitlines():
   h,rel=l.split(maxsplit=1);assert sha(root/rel.lstrip('*'))==h,(name,rel)
 rows=[];R=W/'RECOVERY_EVIDENCE'
 for name,n in [('HOST_CONFIRMED_0197_INTEGRATED.tsv',41),('HOST_CONFIRMED_0198.tsv',56),('HOST_CONFIRMED_0199_INTEGRATED.tsv',21)]:
  rr=table(R/name);assert len(rr)==n
  for x in rr:
   assert mods[x['module']]['sha256']==x['source_sha256'] and sha(R/x['log'])==x['log_sha256']
   assert set(filter(None,(a.strip() for a in x['axioms'].split(','))))<={'propext','Quot.sound'}
  rows+=rr
 assert len({x['declaration'] for x in rows})==118
 assert {x['declaration']:x['axioms'] for x in table(R/'HOST_CONFIRMED_0199.tsv')}=={x['declaration']:x['axioms'] for x in rows[-21:]}
 assert sha(H/'Phase3_0200_HOSTLOGS.zip')==s['host_logs_sha256'];Z=zipfile.ZipFile(H/'Phase3_0200_HOSTLOGS.zip');P='Phase3_0200_HOSTLOGS/'
 def member(n):return Z.read(P+n)
 for l in member('SHA256SUMS_ALL').decode().splitlines():
  h,p=l.split(maxsplit=1);assert digest(member(p.lstrip('*').removeprefix('./')))==h,p
 assert member('FULL/incremental/HOST_BASELINE.json')==(H/'HOST_BASELINE.json').read_bytes()
 expected=load(R/'HOST_DOT_0200/EXPECTED_PROFILES.json');ep=table(H/'ENDPOINTS.tsv');assert len(ep)==len({x['declaration'] for x in ep})==101
 cache={}
 for x in ep:
  p=W/x['source'];assert sha(p)==x['source_sha256'];n=x['declaration'];assert re.search(r'^#print axioms '+re.escape(n)+r'$',p.read_text(),re.M)
  if x['log_member'] not in cache:
   data=Z.read(x['log_member']);cache[x['log_member']]=(digest(data),dict((n,sorted(a.strip() for a in ax.split(',') if a.strip())) for n,_,ax in re.findall(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",data.decode())))
  h,prof=cache[x['log_member']];ax=sorted(a.strip() for a in x['axioms'].split(',') if a.strip());assert h==x['log_sha256'] and prof[n]==ax
  assert set(ax)<={'propext','Quot.sound'}|({'Classical.choice'} if x['scope']=='classical' else set())
  if n in expected:assert set(ax)==set(expected[n]['axioms'])
  if x['scope']=='native':
   iso=member('REPLAY_native/native/'+p.stem+'.log').decode();assert any(k==n and set(a.strip() for a in v.split(',') if a.strip())==set(ax) for k,_,v in re.findall(r"'([^']+)' (does not depend on any axioms|depends on axioms: \[([^\]]*)\])",iso))
 assert len(expected)==81 and set(expected)<={x['declaration'] for x in ep};assert sum(x['scope']=='native' for x in ep)==23
 # Actual host exit markers, not an asserted new execution.
 for path,marker in [('FULL/check.log','Lean default kernel accepts the solution'),('FULL/scope_audit.log','INCREMENTAL FAIL-CLOSED PASS: 822 modules, 31808 constants'),('FULL/audits.log','RESEARCH FAIL-CLOSED'),('FULL/comparison_audit.log','Vendor axiom audit passed: 15760 declarations'),('FULL/graph_coverage.log','PASS full graph Phase III coverage: 7046 public declarations, 822 modules'),('FULL/global_exports.log','PASS SERIAL EXPORTS')]:assert marker in member(path).decode(),path
 tim=list(csv.DictReader(member('FULL/TIMINGS.tsv').decode().splitlines(),delimiter='\t'));latest={t['step']:t['exit'] for t in tim}
 for step in ('incremental','default','check','all_libraries','audits','scope_audit','sector_audit','layers','exact_regressions','prototype','graph','binders','graph_coverage','global_exports','comparison_build','comparison_audit'):assert latest[step]=='0',step
 assert latest['comparison_check']=='1' and 'configuration file not found' in member('FULL/comparison_check.log').decode()
 print('PASS original host manifest; 101 actual endpoint profiles; native and comparison build/audit attestations; downstream checker failure retained',flush=True)
 for n in ('environment','premises','graph'):assert sha(E/(n+'.tsv'))==s['global_'+n+'_sha256']
 assert sha(H/'Axiom-merged.log')==s['raw_environment_sha256']
 for l in (H/'EXPORTS_SHA256SUMS').read_text().splitlines():
  h,n=l.split(maxsplit=1);n=n.lstrip('*').removeprefix('./');p=H/n if n=='Axiom-merged.log' else E/n;assert sha(p)==h,n
 shard=load(E/'SHARDS.json');flat=[m for v in shard.values() for m in v['modules']];assert len(flat)==len(set(flat))==len(mods) and set(flat)==mods.keys() and len(shard)==16
 for tag in shard:
  for k in ('Axiom','Premise'):
   n=f'{k}{tag}.exit';assert (E/n).read_text().strip()=='0' and (E/n).read_bytes()==member('FULL/serial/shards/'+n)
 env={};em=set();att=[];proj_edges=collections.Counter();hdr='record\tname\tkind\tmodule\tinternal\tlevelParams\ttypeHash\tvalueHash\ttypeDeps\tvalueDeps\tallTypeDeps\tallValueDeps'
 with (E/'environment.tsv').open() as f:
  assert next(f).rstrip('\n')==hdr
  for l in f:
   x=l.rstrip('\n').split('\t')
   if x[0]=='M':assert len(x)==12 and x[1]==x[3] and x[1] not in em;em.add(x[1])
   elif x[0]=='C':assert len(x)==12 and x[1] not in env and x[3] in ms;env[x[1]]=x
   elif l.startswith('FULL PROJECT AXIOMS PASS:'):att.append(l.strip())
   else:raise ValueError(l[:200])
 assert em==mods.keys() and len(env)==68219 and att==[s['global_axiom_summary']]
 audit=sum(x[3].startswith(('Audit.','LocalStarAudit.','ResearchAudit.','ReleaseAudit.')) for x in env.values());assert audit==111 and len(env)-audit==68108
 for n,x in env.items():
  for i,j,k in ((8,10,'T'),(9,11,'V')):
   want=[a for a in x[j].split() if a in env];assert x[i].split()==want and len(want)==len(set(want)),(n,k);proj_edges[k]+=len(want)
 print('PASS 68219 constants; 32 shard exit records; full direct dependency filtering',dict(proj_edges),flush=True)
 rec=read_export(E/'premises.tsv',r);assert len(rec)==33283 and set(rec)=={n for n,x in env.items() if x[2]=='theorem'} and all(env[n][3]==t['modul'] for n,t in rec.items())
 ri=r['satzindex'];assert set(rec)<=ri.keys() and len(ri)==33287 and sum(len(t['binder']) for t in rec.values())==133692
 for n,t in rec.items():
  u=ri[n];assert all(t[k]==u[k] for k in ('modul','intern','typ','typ_konstanten','binder_erfassung'))
  assert len(t['binder'])==len(u['binder']) and all(all(v==b[k] for k,v in a.items()) for a,b in zip(t['binder'],u['binder'])),n
 for n in ri.keys()-rec.keys():assert env[n][2]!='theorem' and ri[n]['host_konstantenart']==env[n][2] and ri[n]['modul']==env[n][3]
 for x in ep:
  if x['scope']=='native':assert ri[x['declaration']]['formal_status']=='integriert'
 print('PASS exact 33283 theorem/133692 binder registry coverage and four retained non-theorem anchors',flush=True)
 g=set();nodes={};cnt=collections.Counter()
 for l in (E/'graph.tsv').open('rb'):
  l=l.rstrip(b'\n');assert l not in g;g.add(l);x=l.decode().split('\t');cnt[x[0]]+=1
  if x[0]=='N':assert len(x)==5 and x[1] not in nodes;nodes[x[1]]=(x[2],x[3])
 assert cnt==s['graph_counts'];kind={'thm':'theorem','ind':'inductive'};ids=set()
 for l in (E/'declaration_identity.tsv').open():
  n,k,m,t,v=l.rstrip('\n').split('\t');assert n not in ids and nodes[n]==(m,k);ids.add(n);x=env[n];assert (kind.get(k,k),m,t,v)==(x[2],x[3],x[6],x[7]),n
 assert ids==nodes.keys();prior=set()
 for row in table(W/'CHECKPOINT/GRAPH_INPUTS.tsv'):
  p=W/row['path'];assert sha(p)==row['sha256'];prior.update(p.read_bytes().splitlines())
 alias=set((E/'HISTORICAL_GRAPH_OWNER_ALIASES.tsv').read_bytes().splitlines());assert len(alias)==2 and alias<=prior;prior-=alias
 gd=set(member('FULL/incremental/graph_delta/graph.tsv').splitlines());assert not prior&gd and g==prior|gd and dict(collections.Counter(l.split(b'\t',1)[0].decode() for l in gd))=={'N':26,'T':483,'V':920};del prior,g,gd
 print('PASS 37272 graph identities and exact prior union plus host delta',flush=True)
 bi={}
 for l in (E/'binder_identity.tsv').open():
  n,m,t,v=l.rstrip('\n').split('\t');assert n not in bi;bi[n]=m;assert env[n][2]=='theorem' and (m,t,v)==(env[n][3],env[n][6],env[n][7])
 assert len(bi)==27726;bc=collections.Counter()
 for l in (E/'binders.tsv').open():
  x=l.rstrip('\n').split('\t');assert len(x)==10 and x[0]=='B' and bi[x[1]]==x[2] and int(x[3])==bc[x[1]];bc[x[1]]+=1
 assert sum(bc.values())==120835 and all(bc[n]==len(rec[n]['binder']) for n in bi)
 ds=set()
 for l in (E/'defheads.tsv').open():
  x=l.rstrip('\n').split('\t');assert len(x)==4 and x[0]=='D' and x[1] not in ds and env[x[1]][2] in ('def','opaque') and env[x[1]][3]==x[2];ds.add(x[1])
 assert len(ds)==8946
 for n in ('declaration_identity.tsv','binder_identity.tsv','defheads.tsv','mods.txt','PHASE3_ENDPOINT_PROPOSAL.tsv'):assert (E/n).read_bytes()==member('FULL/graph/'+n)
 Z.close();print('PASS graph binder identities and per-theorem arity agreement; exact host evidence',flush=True)
 from verify_release_readiness import verify_status
 verify_status(s,r['current_release_0200'],load(W/'PHASE_II/KNOWLEDGE_BASE_REV43/GENERATED/VALIDATION_REPORT.json'))
 print('PASS CURRENT HOST_0200 EVIDENCE CONSISTENCY (static and host-attested; not new kernel verification)',flush=True)
if __name__=='__main__':verify()
