import json,collections,re,sys,csv
R='/home/claude/r40/CNNA_R188_PHASE_II_REV40/'
r=json.load(open(R+'RESEARCH_REGISTRY.json')); byid={m['id']:m for m in r['modules']}
thr={t['id']:t for t in r['threads']}
mod={};out=collections.defaultdict(set)
for ln in open('/tmp/cnna_faden_rev39/graph.tsv'):
  f=ln.rstrip('\n').split('\t')
  if f[0]=='N': mod[f[1]]=f[2]
  elif f[0] in 'TV': out[f[1]].add(f[2])
cons=collections.defaultdict(set)
for c,m in mod.items(): cons[m].add(c)
spec=json.load(open(sys.argv[1]))
w=csv.writer(open(sys.argv[2],'w'),delimiter='\t')
w.writerow(['faden','modul','kern','bezug_modul_auf_kern','bezug_kern_auf_modul','befund'])
for t,pat in spec.items():
  core={m for m in cons if re.search(pat,m.split('.')[-1])}
  corec=set().union(*(cons[m] for m in core))
  for i in thr[t]['modules']:
    m=byid[i]['m']
    if m in core: w.writerow([t,m,'ja','','','Kernmodul']); continue
    a=sum(1 for c in cons[m] for x in out[c] if x in corec)
    mc=cons[m]; b=sum(1 for c in corec for x in out[c] if x in mc)
    bef='Thema (benutzt Kern)' if a>0 else ('Träger (vom Kern benutzt)' if b>0 else 'KEIN_DIREKTER_BEZUG')
    w.writerow([t,m,'nein',a,b,bef])
