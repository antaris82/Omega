#!/usr/bin/env python3
"""CNNA: evidence-preserving thread taxonomy and pre-Astra inventory.
Inputs: project registry, editorial seed, an authentic Rev39 Lean environment graph,
        and binder export. Does NOT promote heuristic suggestions to formal facts.
"""
import collections,csv,hashlib,json,re,sys
from pathlib import Path
from datetime import date
R=Path(sys.argv[1]); C=Path(sys.argv[2]); GRAPH=Path(sys.argv[3]); BIND=Path(sys.argv[4]); OUT=Path(sys.argv[5]); OUT.mkdir(parents=True,exist_ok=True)
r=json.loads((R/'RESEARCH_REGISTRY.json').read_text(encoding='utf-8'))
cfg=json.loads(C.read_text(encoding='utf-8'))
sha=lambda p:hashlib.sha256(Path(p).read_bytes()).hexdigest()
mods=r['modules']; byid={m['id']:m for m in mods}; byname={m['m']:m for m in mods}
threads={t['id']:t for t in r['threads']}
assert len(threads)==70 and len(mods)==1472
assert {t['id'] for t in cfg['faeden']}==set(threads)
cs={c['id']:c for c in cfg['komplexe']}; ds={d['id'] for d in cfg['disziplinen']}
assert all(set(c['disziplinen'])<=ds for c in cfg['komplexe'])
assert all(set(f['komplexe'])<=set(cs) and set(f['komplexe'].values())<= {'haupt','neben'} for f in cfg['faeden'])
ids={u['id'] for u in cfg['unterfaeden']}; parents={u['id']:u['teil_von'] for u in cfg['unterfaeden']}
assert len(ids)==len(cfg['unterfaeden']) and all(p in ids or p in threads for p in parents.values())
def ancestor(u):
 seen=set()
 while u in parents:
  if u in seen:raise AssertionError('subthread cycle '+u)
  seen.add(u);u=parents[u]
 return u
assert all(ancestor(i) in threads for i in ids)
# actual kernel exports (no assumption that a graph edge implies a theorem equivalence)
Cnodes={}; nodesByModule=collections.defaultdict(set); useT=collections.defaultdict(set); useV=collections.defaultdict(set)
for ln in GRAPH.open(encoding='utf-8'):
 f=ln.rstrip('\n').split('\t')
 if f[0]=='N':
  Cnodes[f[1]]=(f[2],f[3],f[4]);nodesByModule[f[2]].add(f[1])
 elif f[0]=='T':useT[f[1]].add(f[2])
 elif f[0]=='V':useV[f[1]].add(f[2])
assert len(Cnodes)>20000, len(Cnodes)
registered=collections.defaultdict(set)
for t in threads.values():
 for mid in t['modules']:
  assert mid in byid
  registered[byid[mid]['m']].add(t['id'])
# original source-derived modules and cluster labels
clfile=R/'PHASE_II'/'FADENKLASSIFIKATION_REV40'/'GRAPHCLUSTER_R3.tsv'
if not clfile.exists():clfile=Path(sys.argv[6]) if len(sys.argv)>6 else Path('/not-found')
cluster={}
if clfile.is_file():
 for x in csv.DictReader(clfile.open(encoding='utf-8'),delimiter='\t'):
  cluster[x['module']]=x['cluster']
clusterTh=collections.defaultdict(collections.Counter)
for m,cc in cluster.items():
 for t in registered[m]: clusterTh[cc][t]+=1
# existing theorem index on actual modules
thms=collections.defaultdict(list)
for n,v in r['satzindex'].items():
 if v.get('intern') or v.get('modul') not in byname:continue
 if not (n in Cnodes and Cnodes[n][1]=='thm'):continue
 thms[v['modul']].append(n)
# declared list of nested subthemes -- name-only matches produce proposals, NOT confirmed semantic classification.
subs=cfg['unterfaeden']; submatched={}
for u in subs:
 base=ancestor(u['id']); known={byid[i]['m'] for i in threads[base]['modules']}
 matches=[]
 for m in mods:
  end=m['m'].split('.')[-1].lower()
  if any(p.lower() in end for p in u['modulnamen_muster']):
   matches.append(m['m'])
 submatched[u['id']]=matches
# Subtheme goal suggestions based on REAL theorem names in the matching modules.
def goals_of_modules(modset,limit=4):
 # Higher preference for terminal theorems, iff / characterizations and non-auxiliary names.
 cs_=set().union(*(set(thms.get(m,[])) for m in modset)) if modset else set()
 if not cs_:return []
 use_by=collections.Counter()
 for n in cs_:
  for x in useT.get(n,())|useV.get(n,()):
   if x in cs_:use_by[x]+=1
 def score(n):
  tail=n.split('.')[-1].lower()
  penalty=sum(y in tail for y in ['aux','proof','helper','test','spec'])
  bonus=sum(y in tail for y in ['iff','equiv','canonical','unique','noncommute','nontrivial','nonempty','reconstruct','isomorph','no_global','obstruction','intertwine'])
  return (4*(use_by[n]==0)+2*bonus-4*penalty+min(len(tail),80)/90,n)
 return sorted(cs_,key=score,reverse=True)[:limit]
TGoals={}
for t in threads.values():
 ms={byid[i]['m'] for i in t['modules']};TGoals[t['id']]=goals_of_modules(ms)
# affected theorem prereqs per head in all binder exports
headOcc=collections.defaultdict(list); headsByTheorem=collections.defaultdict(set)
for ln in BIND.open(encoding='utf-8'):
 f=ln.rstrip('\n').split('\t')
 if len(f)<9 or f[0]!='B': continue
 # f[1] declaration, f[3] binder kind, f[5] head class
 cl=('data:' if f[4]=='data' else '')+f[5]; headOcc[cl].append(f[1]);headsByTheorem[f[1]].add(cl)
HEADS=r['praemissen_klassen'];unclosed={k for k,v in HEADS.items() if v.get('kanonizitaet')=='ungeklaert'}
noncanon={k for k,v in HEADS.items() if v.get('kanonizitaet')=='nicht_kanonisch'}
# select target source-verified theorems for every 70 theme threads. A target's role is only a proposal until confirmed.
threadGoals=[]
for t in cfg['faeden']:
 ff=TGoals[t['id']]
 disciplines=sorted({d for k in t['komplexe'] for d in cs[k]['disziplinen']})
 threadGoals.append({'id':t['id'],'name':t['name'],'zielkandidaten':ff,
  'status':'redaktionelle_pruefung_offen','gegenprobe':'Deklaration in Environment und aktuellem Satzindex vorhanden; keine semantische Endzielgarantie',
  'komplexe':t['komplexe'],'disziplinfelder_aus_komplexen':disciplines,
  'fachliche_reichweite':'komplexuebergreifend_indiziert' if len(disciplines)>1 else 'eindisziplinar_indiziert',
  'offene_praemissen_in_zielkandidaten':sorted({h for name in ff for h in headsByTheorem.get(name,()) if h in unclosed|noncanon})})
subGoals=[]
for u in subs:
 ms=submatched[u['id']]
 goal=goals_of_modules(ms,limit=3)
 subGoals.append({'id':u['id'],'teil_von':u['teil_von'],'name':u['name'],
  'quellmodule':ms[:80],'quellmodule_anzahl':len(ms),'zielkandidaten':goal,
  'status':'redaktioneller_vorschlag_zu_pruefen' if ms else 'quellenanker_fehlt',
  'mehrfachzugehoerigkeit':'module_koennen_ueber_mehrere_Unterfaeden_gehen'})
# Semantic evidence for missing module candidates: registry hints + direct imports + cluster + subtheme name matches.
# Narrow editorial review: checked source definitions and module subjects, not statement equivalence.
CURATED={
 'LocalStar.ZornCoord':('T18','Z8, dot3, crs, zmulS'),
 'LocalStar.ZornG2Coord':('T18','G14, matG, brMat'),
 'LocalStar.ZornDerivationLie':('T18','mcommG, checkM'),
 'LocalStar.ZornCarrier':('T18','TT, addT, smulT'),
 'LocalStar.QuaternionLie':('T16','hbr, jacH'),
 'LocalStar.CliffordCore':('T16','cl4, vecG'),
 'LocalStar.CliffordModel':('T16','IsHom, pmap'),
 'LocalStar.CliffordShell':('T16','LS, phi'),
 'LocalStar.ResponseLie':('T16','opSmul, opMul_smul_left'),
 'LocalStar.ResponsePLieBasis':('T16','CenterZero, PCarrier'),
 'LocalStar.BarycentricMetric':('T07','bdist, bdist_triangle'),
 'LocalStar.BarycentricFlowFinite':('T07','flow_realize_root, flow_realize_nonneg'),
 'LocalStar.BarycentricRealFlow':('T07','absR_mk, absR_add_le'),
 'LocalStar.GenericPrefixPresentation':('T03','PresentedStepOn, PresentedRelOn'),
 'LocalStar.PresentedPrefixEquivalence':('T03',''),
 'LocalStar.GreenCore':('T24','sing, hsing'),
 'LocalStar.GreenSolve':('T24','SymmOn, PosDefOn'),
}
for mm,(tt,decls) in CURATED.items():
 assert mm in byname and tt in threads
 src=(R/byname[mm]['p']).read_text()
 for dn in [x.strip() for x in decls.split(',') if x.strip()]:
  assert re.search(r'\b'+re.escape(dn)+r'\b',src),(mm,dn)
rows=[];missing_math=[]; vcount=collections.Counter(); review=[]
for m in mods:
 name=m['m']; ts=sorted(registered.get(name,()))
 if ts:
  status='registermitgliedschaft_vorhanden'
  p=ts[0] if len(ts)==1 else ''
  proposal=[];evidence=['registry.threads.modules']; score_note='keine_exklusive_primaerwahl_bei_mehrfachzuordnung'
 elif m['layer']=='Verification':
  status='infrastruktur_verifikation';p='';proposal=[];evidence=['layer=Verification'];score_note='kein_mathematischer_Faden_erzwungen'
 else:
  sc=collections.Counter()
  ev=collections.defaultdict(list)
  for t in m.get('theme_candidates',[]):
   if t in threads:sc[t]+=1.0; ev[t].append('Registry.theme_candidates (heuristisch)')
  # A reviewed source-specific rescue for a newly introduced arithmetical module.
  if name=='Rootless_Global.G761SigmaOneArithHierarchy':
   for t in ('T01','T06'):
    sc[t]+=1.5;ev[t].append('Originalquelle G761: Bool-arithmetische Komprehension / Zahlanalysis')
  # direct dependency to already registered thematic modules
  for d in m['deps']:
   dn=byid[d]['m']
   for t in registered.get(dn,()): sc[t]+=2.5;ev[t].append('direkter_Import:'+dn)
  # module-name matches are narrow semantic hints, not directory based
  for u in subs:
   if name in submatched[u['id']]:
    t=ancestor(u['id']);sc[t]+=3;ev[t].append('Unterfaden-Muster:'+u['id'])
  # actual TYPE and VALUE edges to constants of mapped modules
  refsT=collections.Counter();refsV=collections.Counter()
  for c in nodesByModule.get(name,()):
   for kind,ref,wt in [('T',useT.get(c,()),0.04),('V',useV.get(c,()),0.02)]:
    for target in ref:
     m2=Cnodes.get(target)
     if m2 is None:continue
     for t in registered.get(m2[0],()):
      if m2[0]==name:continue
      (refsT if kind=='T' else refsV)[t]+=1
  for t,v in refsT.items():
   sc[t]+=min(2.,v*.035)
   if v>=3:ev[t].append(f'T-Kanten:{v}')
  for t,v in refsV.items():
   sc[t]+=min(1.,v*.012)
   if v>=5:ev[t].append(f'V-Kanten:{v}')
  if name in cluster:
   csupport=clusterTh.get(cluster[name],collections.Counter())
   for t,cnt in sorted(csupport.items(),key=lambda kv:(-kv[1],kv[0]))[:8]:
    if cnt>=3:sc[t]+=0.3*min(cnt/15,1.);ev[t].append(f'Louvain-{cluster[name]} (nur_Signal)')
  proposal=[t for t,v in sorted(sc.items(),key=lambda kv:(-kv[1],kv[0]))[:4] if v>=.5]
  p=proposal[0] if proposal else ''
  score_note=';'.join(f'{t}:{sc[t]:.2f}' for t in proposal)
  evidence=[f'{t}({",".join(ev[t][:5])})' for t in proposal]
  # no declarations -> possible source aggregator; do not automatically assert infrastructure
  status='mehrfachvorschlag_unbestaetigt' if proposal else 'manuelle_Quellpruefung_noetig'
  if name in CURATED:
   p=CURATED[name][0]
   status='fachgegenstand_quellgeprueft_primar'
   if p in proposal: proposal=[p]+[t for t in proposal if t!=p]
   else: proposal=[p]+proposal[:3]
   evidence.insert(0, 'Manueller Quellengegenstand: '+CURATED[name][1])
  missing_math.append(m)
  review.append((m,sc,proposal,ev))
 if status=='fachgegenstand_quellgeprueft_primar':vcount['quellgepruefte_17']+=1
 if status=='mehrfachvorschlag_unbestaetigt':vcount['proposals']+=1
 if status=='manuelle_Quellpruefung_noetig':vcount['no_proposal']+=1
 rows.append({'modul':name,'pfad':m['p'],'schicht':m['layer'],'registrierte_faeden':';'.join(ts),
  'status':status,'primaervorschlag':p,'weitere_vorschlaege':';'.join(proposal[1:]),
  'evidenz':'; '.join(evidence)[:2500],'wertung':score_note,
  'konstanten_im_aktuellen_graph':len(nodesByModule.get(name,())),'graphcluster_r3':cluster.get(name,''),'aufgabe':'Quellinhalt und Endziel bestaetigen; abweichende Fadenzugehoerigkeit erlauben' if not ts and m['layer']!='Verification' else ''})
# Typed evidence relations. No relation of semantic equivalence without audited proof.
REL=[]
# editorial nestings - source labels are editorial
for u in subs:REL.append({'typ':'teil_von','von':u['id'],'nach':u['teil_von'],'beleg':'redaktionell:taxonomie_seed','status':'redaktionell_vorgeschlagen'})
threadKeys=sorted(threads)
for i,a in enumerate(threadKeys):
 am={byid[x]['m'] for x in threads[a]['modules']}
 for b in threadKeys[i+1:]:
  bm={byid[x]['m'] for x in threads[b]['modules']}
  shared=am&bm
  if shared:
   REL.append({'typ':'kreuzt','von':a,'nach':b,'beleg':'gemeinsame_registry_module:'+','.join(sorted(shared)[:4]),'status':'syntaktischer_befund', 'anzahl':len(shared)})
# direct imports can imply use of other thread's module, not transport equivalence.
imports=collections.defaultdict(list)
for m in mods:
 sourceTs=registered.get(m['m'],())
 for dep in m['deps']:
  depm=byid[dep]['m'];depTs=registered.get(depm,())
  for a in sourceTs:
   for b in depTs:
    if a!=b:imports[(a,b)].append((m['m'],depm))
for (a,b),vals in sorted(imports.items()):
 REL.append({'typ':'benutzt','von':a,'nach':b,'status':'syntaktischer_import_befund',
 'anzahl_direkter_importbeziehungen':len(vals),'beleg':';'.join(x+' → '+y for x,y in vals[:3])})
# Bridge hypotheses are explicitly proposals: never silently turn them into 'transportiert'.
for b in r.get('bridge_hypotheses',[]):
 th=[i for i in b.get('threads',[]) if i in threads]
 if len(th)>=2:
  REL.append({'typ':'analog_kandidat','von':th[0],'nach':th[1],'status':'offene_bruecke_kandidat',
   'beleg':b['id']+' '+b.get('question','')[:240],'genannte_faeden':th})
# New Future-ToDo snapshots, not overrides of the existing six FR records.
PREM=[]
for k,v in HEADS.items():
 st=v.get('kanonizitaet')
 if st not in ('ungeklaert','nicht_kanonisch'):continue
 occ=headOcc.get(k,[])
 examples=list(dict.fromkeys(occ))[:5]
 PREM.append({'id':('FR-PREM-KOPF-' if st=='ungeklaert' else 'FR-PRIN-')+hashlib.sha1(k.encode()).hexdigest()[:9],
 'kopf':k,'status':'offen_klassifikationspflicht' if st=='ungeklaert' else 'expliziter_zusatzvertrag_nicht_beseitigt',
 'bisherige_klassifikation':st,'begruendung':v.get('begruendung',''),
 'vorkommen_aktuelle_binderdatei':len(occ),'beispielsaetze':examples,
 'beweispflicht':'Originaltypen und Datenparameter prüfen; globale Ableitbarkeit und Satz-spezifische Beseitigung trennen.',
 'wiederaufnahme':'Neue konkrete Instanz, Abbaubeweis, Gegenmodell oder notwendiger Hauptfaden-Zielsatz.',
 'hinweis':'Ein Kopf ist kein unabhängiges Axiom und die Anzahl Köpfe ist keine Anzahl unbewiesener Sätze.'})
assert sum(z['bisherige_klassifikation']=='ungeklaert' for z in PREM)==26
assert sum(z['bisherige_klassifikation']=='nicht_kanonisch' for z in PREM)==47
# files
def writecsv(fn,items,cols):
 with (OUT/fn).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(items)
(OUT/'FADEN_TAXONOMIE.json').write_text(json.dumps(cfg,ensure_ascii=False,indent=2)+'\n')
(OUT/'FADEN_ZIELE_KANDIDAT.json').write_text(json.dumps({'hauptfaeden':threadGoals,'unterfaeden':subGoals},ensure_ascii=False,indent=2)+'\n')
writecsv('MODULE_ZUORDNUNG_1472.tsv',rows,list(rows[0]))
writecsv('MODULE_REVIEW_476.tsv',[x for x in rows if x['schicht']!='Verification' and not x['registrierte_faeden']],list(rows[0]))
writecsv('BEZIEHUNGEN_TYPISIERT.tsv',REL,['typ','von','nach','status','beleg','anzahl','anzahl_direkter_importbeziehungen','genannte_faeden'])
writecsv('FAEDEN_ZIELSATZ_KANDIDATEN.tsv',[{'faden':t['id'],'name':t['name'],'ziel':n,'typ':r['satzindex'].get(n,{}).get('typ','')[:650],
 'modul':Cnodes[n][0], 'status':'Quell- und Environment-Existenz bestätigt, Endzielauswahl offen'} for t in threadGoals for n in t['zielkandidaten']],['faden','name','ziel','typ','modul','status'])
(OUT/'FUTURE_PRAEMISSEN_73.json').write_text(json.dumps(PREM,ensure_ascii=False,indent=2)+'\n')
(OUT/'FADEN_TAXONOMIE_SUMMARY.json').write_text(json.dumps({
 'quelle_registry_rev':r['meta']['revision'],'disziplinen':len(cfg['disziplinen']),'komplexe':len(cs),
 'registerfaeden':len(threads),'unterfaeden_provisorisch':len(subs),
 'unterfaeden_ohne_modulnamen_anker':sum(not submatched[u['id']] for u in subs),
 'module':len(mods),'module_mit_alter_Registermitgliedschaft':sum(bool(registered.get(m['m'])) for m in mods),
 'verifikationsmodule_ohne_Thread':sum(m['layer']=='Verification' and not registered.get(m['m']) for m in mods),
 'mathematische_module_ausserhalb_alter_registry':len(missing_math),'zuordnungsauswertung':dict(vcount),
 'nicht_kanonische_praemissenkoepfe':len(noncanon),'ungeklaerte_praemissenkoepfe':len(unclosed),
 'futureresearch_praemissenakten':len(PREM),'relationsarten':dict(collections.Counter(z['typ'] for z in REL)),
 'environment_graph':{'knoten':len(Cnodes),'typenkanten':sum(map(len,useT.values())),
  'rumpfkanten':sum(map(len,useV.values()))},
 'vorlaeufig':'Astra NOT_READY bis redaktioneller Prüfung der Module/Zielsätze und Hauptfaden-Praemissen',
 'quellen_sha256':{'rev39_registry':sha(R/'RESEARCH_REGISTRY.json'),'lean_graph':sha(GRAPH),
  'binder_export':sha(BIND),'taxonomy_seed':sha(C),'cluster_r3':sha(clfile) if clfile.is_file() else None},
 },indent=2,ensure_ascii=False)+'\n')
# selected comparison sample lines for readable report
priorities=[]
for row in rows:
 if row['status'] in ('mehrfachvorschlag_unbestaetigt','manuelle_Quellpruefung_noetig'):
  priorities.append(row)
priorities=sorted(priorities,key=lambda x:(x['status']=='manuelle_Quellpruefung_noetig', int(x['konstanten_im_aktuellen_graph']),x['modul']),reverse=True)
writecsv('PRIORISIERTE_MODULE.tsv',priorities,list(rows[0]))
print((OUT/'FADEN_TAXONOMIE_SUMMARY.json').read_text())
