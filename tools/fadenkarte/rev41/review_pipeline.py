#!/usr/bin/env python3
"""Rev41 source-bound review overlay; does not promote machine proposals to verified theorems."""
import argparse,csv,json,re,hashlib,collections,sys
from pathlib import Path
p=argparse.ArgumentParser();p.add_argument('root');p.add_argument('out');p.add_argument('review');p.add_argument('graph');p.add_argument('binders');a=p.parse_args()
root,out,review,graph,binders=map(Path,(a.root,a.out,a.review,a.graph,a.binders))
out.mkdir(parents=True,exist_ok=True)
r=json.loads((root/'RESEARCH_REGISTRY.json').read_text());threads={t['id']:t for t in r['threads']};mods={m['m']:m for m in r['modules']};byid={m['id']:m for m in r['modules']}
sha=lambda p:hashlib.sha256(p.read_bytes()).hexdigest()
readcsv=lambda p:list(csv.DictReader(p.open(encoding='utf-8'),delimiter='\t'))
def writecsv(name,rows,cols):
 with (out/name).open('w',encoding='utf-8',newline='') as f:
  w=csv.DictWriter(f,fieldnames=cols,delimiter='\t',extrasaction='ignore');w.writeheader();w.writerows(rows)
def dump(name,obj): (out/name).write_text(json.dumps(obj,ensure_ascii=False,indent=2,sort_keys=True)+'\n',encoding='utf-8')
goals=readcsv(review/'TRANCHE1_ZIELSAETZE_ALGEBRA.tsv');membership=readcsv(review/'TRANCHE1_MITGLIEDSCHAFT_T16_T17_T18.tsv');rels=readcsv(review/'TRANCHE1_BEZIEHUNGEN.tsv')
assert len(goals)==45 and len(membership)==158 and len(rels)==9
# Provenance check; old graph remains a snapshot, not a replacement for a fresh export.
for f,h in [(graph,'e52706073a893fe0717393c3c1b2319b58fbf3c7b218b54cc166d39d7ad78f6e'),(binders,'8afc6ce7d32b001567a33ee28316733e23f38e5e9d0fce3fb5d5119d1a648ea3')]:assert sha(f)==h,(f,sha(f))
# Cross-check each source anchor and exact declaration; no theorem reconstructed from names.
seen_goal=[]; review_by_key=collections.defaultdict(list)
for row in goals:
 name=row['zieldeklaration'];m=row['modul'];assert m in mods and name in r['satzindex'],(m,name)
 assert r['satzindex'][name]['modul']==m,(name,m)
 site=row['quellort'];path,lineno=site.rsplit(':',1);assert mods[m]['p']==path,(path,m)
 src=(root/path).read_text(encoding='utf-8').splitlines(); i=int(lineno)
 assert 1<=i<=len(src) and re.search(r'\b(?:theorem|lemma|def|abbrev)\s+'+re.escape(name.split('.')[-1])+r'\b',src[i-1]),(name,path,lineno,src[i-1][:130])
 status=row['status'];isgoal=('verworfen' not in status and 'umzuordnen' not in status and 'kreuzungssatz' not in status and 'teilziel' not in status)
 review_by_key[(row['faden_oder_unterfaden'],name)].append(row)
 seen_goal.append(dict(row,quellen_hash=sha(root/path),als_endziel_quellbestaetigt='ja' if isgoal else 'nein', redaktionell_freigegeben='nein'))
writecsv('TRANCHE1_QUELLGEPRUEFT_45.tsv',seen_goal,list(seen_goal[0]))
# Register module-to-thread edges, and review all 158 existing membership edges with documented counterevidence.
oldedges=[];review_map={(x['faden'],x['modul']):x for x in membership}
assert len(review_map)==158
for t in sorted(threads):
 for mid in threads[t]['modules']:
  m=byid[mid];name=m['m'];rr=review_map.get((t,name))
  state='ungepruefte_altzuordnung';action='quellpruefung_erforderlich';note='Registry-Altzuordnung ist kein fachlicher Nachweis';theory=''
  if rr:
   theory=rr['befund'];note='T/V-Analyse zu redaktionell gesetztem Kern; kein Ausschluss indirekter Zusammenhänge'
   if rr['befund']=='Kernmodul': state='review_kernmodul';action='inhaltlich_bestaetigung_ausstehend'
   elif rr['befund']=='Thema (benutzt Kern)':state='review_direkter_bezug';action='fachliche_rolle_pruefen'
   else:
    state='kein_direkter_TV_bezug';action='fachliche_rolle_klaeren'
    if t=='T18' and 'ResponseLorentzB13' in name:
     state='altt18_ueberhang_B13';action='ENTFERNUNG_AUS_T18_EMPFOHLEN;T17_PRUEFEN'
    elif t=='T16' and ('ResponseGenesis' in name or 'B13' in name):
     state='altt16_genesis_nebenfaden';action='U-16-BIRTH_PRUEFEN'
  oldedges.append({'faden':t,'modul':name,'pfad':m['p'],'status':state,'aktion':action,'befund':theory,'pruefmethode':note,'quellenhash':sha(root/m['p'])})
assert sum(x['status']=='altt18_ueberhang_B13' for x in oldedges)==14
writecsv('ALLE_ALTEN_MITGLIEDSCHAFTEN_REVIEW.tsv',oldedges,list(oldedges[0]))
# For old 280 heuristic goals: demote all nonreviewed; retain review decisions, but no automatic approval.
old=json.loads((root/'PHASE_II/FADENKLASSIFIKATION_REV40/FADEN_ZIELE_KANDIDAT.json').read_text());legacy=[]
for x in old['hauptfaeden']:
 for n in x['zielkandidaten']:
  dec=review_by_key.get((x['id'],n));status='unbestaetigter_Namenskandidat' if not dec else '|'.join(d['status'] for d in dec)
  legacy.append({'faden':x['id'],'deklaration':n,'status':status,'wirksames_endziel':'nein','pruefer':('Claude Tranche 1' if dec else 'keiner'), 'hinweis':'Nach Namen generiert; keine automatische Promotion'})
writecsv('ALTZIELE_280_ENTWERTET.tsv',legacy,list(legacy[0]))
# Only reviewed, nonnegative, nonintermediate goals are exported to the reviewer-facing curated view.
curated=collections.defaultdict(list)
for row in seen_goal:
 if row['als_endziel_quellbestaetigt']=='ja': curated[row['faden_oder_unterfaden']].append({'theorem':row['zieldeklaration'],'modul':row['modul'],'source':row['quellort'],'role':'inhaltlich_quellbestaetigter_endzielkandidat','status':'auswahl_redaktionelle_freigabe_ausstehend','reason':row['begruendung'],'scope_note':row['restunsicherheit']})
# G769 is externally kernel checked, loose candidate, and MUST NOT become a compiled module silently.
loose=review/'G769PCarrierZornDerivations.lean';assert 'r40PCarrier_zornDerivation' in loose.read_text()
auditlog=(root/'PHASE_II/FADENKLASSIFIKATION_REV41'/'HOSTBELEG_G769.txt')
# Correct independent anchor checks for 9 relation rows.
relation_checked=[]
for row in rels:
 status=row['status'];anchor=row['zeugensatz'];dst=row['quellort'];
 if status.startswith('kernelgeprueft'):
  for term in [y.strip() for y in anchor.split(' + ')]:
   assert term in r['satzindex'],('relation-theorem-not-in-registry',term)
 elif 'G769' in anchor:
  assert 'r40PCarrier_zornDerivation' in loose.read_text()
 relation_checked.append(dict(row,quelle_geprueft='ja' if not status.startswith('offen') else 'hypothese_ohne_zeugensatz', freigabe='nein_ausserhalb_review'))
writecsv('BEZIEHUNGEN_TRANCHE1_GEPRUEFT.tsv',relation_checked,list(relation_checked[0]))
# Classification seed corrections are proposals until editorial acceptance, with no file-name regex as mathematical evidence.
seed=json.loads((root/'tools/fadenkarte/rev40/FADEN_TAXONOMIE_SEED.json').read_text());
assert len(seed['faeden'])==70 and len(seed['unterfaeden'])==60
seed['schema']='cnna-fadenklassifikation/2.0-KANDIDAT'; seed['epistemic_status']='rev41_inhaltliche_review_overlay_mit_unbestaetigten_70_faeden'
for d in seed['disziplinen']:
 if d['id']=='D-PHYS':d['name']='Mathematische Positivitaets-, Paarungs- und Skalenstrukturen (keine Physikzuweisung)'
 if d['id']=='D-META':d['name']='Audit und Forschungsorganisation (Infrastruktur, keine mathematische Disziplin)'
for k in seed['komplexe']:
 if k['id']=='K-PHYS':k['name']='Positive Paarungen, relative Skalen und regionale Dualitaetsfragen'
 if k['id']=='K-META':k['name']='Infrastruktur: Registry, Audit und methodische Grenzen';k['status']='infrastruktur_kein_mathematischer_Komplex'
for f in seed['faeden']:
 if f['id']=='T57':f['name']='Positive Energiepaarungen, Zustandsfunktionale und Kovarianzfragen'
 if f['id']=='T58':f['name']='Relative Hoehe, Skalenrelationen und Ordnungsinvarianten'
 if f['id']=='T65':f['name']='Regionale Dualitaet, Zentrum und Kopplungsobstruktionen'
for u in seed['unterfaeden']:
 if u['id']=='U-16-CLIFF':u['modulnamen_muster']=sorted(set(u['modulnamen_muster']+['CliffordShell','CliffordSpinCerts']))
 if u['id']=='U-18-ZORN':u['modulnamen_muster']=sorted(set(u['modulnamen_muster']+['ZornCarrier','ZornPerm','ZornHistory','ZornObstruction','ZornTransport']))
 if u['id']=='U-16-LIE':u['modulnamen_muster']=sorted(set(u['modulnamen_muster']+['ResponsePLieBasis','ResponsePLieTransport','ResponseFullLieBasis','ResponseFullLieTransport','ResponseLie']))
 if u['id']=='U-42-TWIST':u['name']='Twist und signierte Operatoren (keine Netzwerk-Splits)';u['modulnamen_muster']=['Twist']
seed['unterfaeden'].append({'id':'U-42-SPLIT','name':'Markierte Split-Lie-Strukturen (nicht Netzwerkverzweigungen)','teil_von':'T42','modulnamen_muster':[],'explizite_module':['Rootless_Global.G662HaarSplitLieGeneration','Rootless_Global.G664HaarMarkedSignedPrincipalChart'],'status':'tranche1_quellbestaetigt_beispiele_nicht_erschoepfend'})
seed['methodische_wache']='Module/Unterfaeden-Namen sind nur Suchhilfen. Wirksame Ziele ausschliesslich aus quellengeprueften Einzelentscheidungen. Kein Ziel allein wegen iff/unique/Kanonizitaet.'
dump('TAXONOMIE_REV41_KANDIDAT.json',seed)
faeden=[]
for t in seed['faeden']:
 faeden.append({'id':t['id'],'name':t['name'],'komplexe':t['komplexe'],'zielsaetze':curated.get(t['id'],[]), 'status':'tranche1_quellreview_teilweise' if t['id'] in {'T16','T17','T18','T42'} else 'fachliche_Endziele_noch_ungeprueft', 'keine_automatische_zielauswahl':True})
dump('WIRKSAME_FADENZIELE_REV41.json',{'faeden':faeden,'unterfaeden_ziele':dict(sorted(curated.items())), 'hinweis':'Nicht gelistete Ziele sind NICHT redaktionell freigegeben. Unterfadenbelege Tranche 1 sind quellengeprüft, nicht Vollständigkeit.'})
# Reviewer queue: all theorems in registered modules, no synthetic ranking via names. Use source module & direct type to make semantic decisions inspectable.
queue=[]
for t in sorted(threads):
 for mid in threads[t]['modules']:
  m=byid[mid]
  if m.get('layer')=='Verification':continue
  for name,stmt in r['satzindex'].items():
   if stmt.get('modul')!=m['m'] or stmt.get('intern'):continue
   queue.append({'faden':t,'theorem':name,'modul':m['m'],'quelle':m['p'],'typ':stmt.get('typ','')[:1400], 'pruefstatus':'offene_semantische_endzielpruefung','beleg':'Lean-Satzindex; alter Registry-Modulhinweis','hinsicht':'Typinhalt, Voraussetzungen und Beweisabhaengigkeit pruefen; keine Namenswertung'})
# Deterministic, across duplicate members.
queue.sort(key=lambda x:(x['faden'],x['modul'],x['theorem']))
writecsv('VOLLSTAENDIGE_ZIELPRUEFQUEUE_70.tsv',queue,list(queue[0]))
# Restrict claim: old target candidate distinct count is a fact, not useful coverage.
summary={'review_tranche':1,'reviewed_goal_decisions':len(seen_goal),'reviewed_old_membership_edges':len(membership),'all_old_membership_edges':len(oldedges),'t18_B13_without_direct_evidence':14, 'effective_main_threads_with_review':sum(bool(curated.get(t)) for t in threads),'unique_legacy_goals':len({x['deklaration'] for x in legacy}), 'legacy_goal_rows':len(legacy),'curated_endziel_candidates':sum(len(x) for x in curated.values()), 'curated_subthreads_with_endziel_candidates':sum(k.startswith('U-') for k in curated), 'reader_queue_rows':len(queue),'remaining_threads_without_review':len(threads)-4,'G769_status':'extern_kernelerprobt_nicht_im_Lake_integriert','astra':'NOT_READY','kernel_test_this_run':False,'reference_source_hash':sha(root/'RESEARCH_REGISTRY.json'),'source_sha256':{f:sha(review/f) for f in ['REVIEW_REV40_CLAUDE.md','TRANCHE1_ZIELSAETZE_ALGEBRA.tsv','TRANCHE1_BEZIEHUNGEN.tsv','TRANCHE1_MITGLIEDSCHAFT_T16_T17_T18.tsv','G769PCarrierZornDerivations.lean']},'raw_graph_sha256':sha(graph),'binder_sha256':sha(binders)}
dump('SUMMARY_REV41.json',summary)
gate={'status':'NOT_READY_FOR_ASTRA','wichtig':'Die 70 Fäden sind nicht semantisch abgeschlossen; automatische Namensziele sind entwertet.', 'offene_entscheidungen':{'alt_mitgliedschaft_unreviewed':sum(x['status']=='ungepruefte_altzuordnung' for x in oldedges),'hauptfaeden_ohne_tranche1_review':66,'neue_modulzuordnungen_nicht_vollstaendig_geprueft':459,'unterfaeden_noch_nicht_erschoepfend':True,'quellen_review_kandidat_ist_keine_kernelaussage':True}, 'astrolauf_ausgefuehrt':False,'nachste_tranche':['K-HOL T39–T41 und T43','restliche Komplexe mit semantischen Quellen-Zielsätzen','alte Registry-Zuordnungen sämtlicher T-Fäden','fresh Kernel-Environment nach etwaiger G769-Modulintegration','Prämissen in vollständiger Abhängigkeitshülle prüfen']}
dump('ASTRA_GATE_REV41.json',gate)
report=f'''# CNNA Rev41 – semantische Fadenprüfung und Übergabe vor Astra

**Status:** NOT_READY. Rev40-Hostpatch unverändert als mathematische Basis; **keine neue Lake-Mathematik**. Die G769-Datei wurde extern in der Rev40-Buildumgebung kernelgeprüft, ist aber noch **nicht** in ein Lake-Modul integriert.

## Korrektur der Methode

Die 280 automatisch durch Namen wie `iff`, `canonical` oder `unique` ausgewählten Ziele sind **als mathematische Endziele entwertet**. Darunter befinden sich nur {summary['unique_legacy_goals']} verschiedene Sätze. Für weitere Komplexe gibt es deshalb **keine automatische Aufwertung** mehr: Nur überprüfte Originaltypen, Abhängigkeiten und redaktionelle fachliche Argumente können einen Zielstatus begründen. `VOLLSTAENDIGE_ZIELPRUEFQUEUE_70.tsv` enthält {len(queue)} vollständig nach Thread/Modul geordnete Satzvorkommen **ohne Namensscore**, nicht als bestätigte Endziele.

## Tranche 1 – belastbare Ergebnisse

- **45** Originalentscheidungen sind gegen vorhandene Satznamen, den Registermodulbezug und die Originalquellzeilen geprüft. Die Auswahlentscheidung stammt von Claudes Review; die Quellenexistenz wurde hier erneut überprüft.
- **158** ältere Mitgliedschaftsentscheidungen aus T16/T17/T18 liegen mit direktem T-/V-Befund vor; **{len(oldedges)}** ältere Registry-Mitgliedschaftskanten sind in der Gesamtprüfung aufgeführt. Nicht geprüfte Kanten bleiben als solche markiert.
- **14 B13-Module im alten T18** haben in der vorliegenden Kernwahl keinen direkten T-/V-Bezug zu Zorn. Entfernung aus T18 ist *vorgeschlagen*, nicht automatisch vollzogen: Ein fehlender direkter Graphbezug ist kein Unmöglichkeitsbeweis.
- T16: Genesis-Kette und eigentlicher Clifford-/Quaternion-/Lie-Kern werden getrennt zur redaktionellen Entscheidung vorgelegt. `U-16-BIRTH` besteht bereits, die Überarbeitung nutzt es gezielt.
- T42: `U-42-SPLIT` ist als fachlicher Unterfadenkandidat für G662 und G664 ergänzt; Netzwerk-`Split`-Module werden nicht mehr allein über dieses Wort zugewiesen.
- G769: Lie-verträgliche Zorn-Derivation aus dem P-Träger als extern kernelgeprüfte Quelle; Import in die volle Lake-Umgebung steht noch aus. Die durch ihn gestützte Kante wird nicht als bereits integriert ausgewiesen.
- K-PHYS wird als mathematischer Positivitäts-/Skalen-/Dualitätskomplex umbenannt; K-META ist Infrastruktur und kein mathematischer Komplex.

## Nachgewiesene Grenzen

- `kein direkter T-/V-Bezug` ist weder mathematische Disjunktheit noch automatisch eine falsche Fachzuordnung.
- Eine Zieldeklaration, die im Kernel existiert, ist nicht deshalb der Endsatz eines Fadens.
- Gleiches Signaturpaar (1,3) von Quaternionen-Norm und B13-Form ist **keine** nachgewiesene Isometrie; der Faktor 5 begründet keine Konstruktion.
- Die 47 **nichtkanonischen** Köpfe sind zusätzliche, bereits klassifizierte Verträge. Nur die 26 **ungeklärten** Köpfe sind noch nicht klassifiziert. Es sind nicht „73 offene ToDos“.
- Fachliche Mehrfachzugehörigkeit bleibt erlaubt; vorhandene Altzuordnungen sind nur ein Revieweingang.

## Verbindliche Folgeprüfung

1. Tranche 2 mit K-HOL (T39–T41) und T43; anschließend sämtliche verbleibenden Komplexe anhand von Typen, mathematischen Endzielen, Gegenbeispielen und gegenseitigen Abhängigkeiten.
2. Alle alten und neuen Modulzuordnungen einschließlich Nebenfäden prüfen. Kein Freigabegate durch pauschales Future-ToDo umgehen.
3. Nach neuen produktiven Lean-Modulen frischen Graph-/Binderexport erstellen; keinen Rev39-Graphen als aktuellen Graphen ausgeben.
4. Erst nach bestätigten Zielmengen, Trägern und prämissenbezogenen Geltungsbereichen die Fadenkarte neu berechnen und Astra freigeben.
'''
(out/'BEFUNDE_REV41.md').write_text(report,encoding='utf-8')
print(json.dumps(summary,ensure_ascii=False,indent=2))
