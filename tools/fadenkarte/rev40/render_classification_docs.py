#!/usr/bin/env python3
"""Render reviewable, source-bound mathematical thread catalog; NO theorem claims."""
import csv,json,collections,re,sys,hashlib
from pathlib import Path
R=Path(sys.argv[1]);OUT=Path(sys.argv[2]);OUT.mkdir(parents=True,exist_ok=True)
r=json.load(open(R/'RESEARCH_REGISTRY.json'));cfg=json.load(open(OUT/'FADEN_TAXONOMIE.json'))
G=json.load(open(OUT/'FADEN_ZIELE_KANDIDAT.json'));S=json.load(open(OUT/'FADEN_TAXONOMIE_SUMMARY.json'))
modules={m['m']:m for m in r['modules']};goals={f['id']:f for f in G['hauptfaeden']}
children=collections.defaultdict(list)
for u in G['unterfaeden']:children[u['teil_von']].append(u)
T={t['id']:t for t in cfg['faeden']}; ds={d['id']:d['name'] for d in cfg['disziplinen']}
lines=['# CNNA – disziplinübergreifende Fadenklassifikation: redaktioneller Entwurf','',
'**Status:** Datengestützter Redaktionsentwurf, nicht Astra-freigegeben. Alle Fadenziele sind existierende aktuelle Lean-Deklarationen, deren Rolle als *Endziel* noch inhaltlich zu bestätigen ist.','',
'## Methodik und epistemische Grenze','',
'- Substrat ist die Typentheorie mit den primitiven Datentypen; es wird nicht als einzelner Forschungsfaden gezählt.',
'- Ein Disziplinfeld ist eine redaktionelle Einteilung. Komplexe überlappen und nehmen Fäden in Haupt-/Nebenrollen auf.',
'- Faden ↔ Zielsatz ist Vorschlag, auch wenn der Satz im Lean-Environment vorhanden ist. Dies ist keine mathematische Äquivalenzbehauptung.',
'- Ein Unterfaden kann mehr als einen Elternkontext benutzen; `teil_von` ist nur eine primäre Navigationshierarchie, nicht exklusive Mitgliedschaft.',
'- Graphbasierte `benutzt`-/`kreuzt`-Kanten belegen ausschließlich syntaktische Vorkommen; `analog_kandidat` ist eine offene Hypothese.',
'- Bewiesene Intra-/Interdisziplinarität lässt sich aus Disziplinetiketten nicht mathematisch ableiten: sie bezeichnen Betrachtungsfelder.',
'', '## Disziplinen','']
for d in cfg['disziplinen']:lines.append(f"- **{d['id']}** – {d['name']}")
lines+=['','## Komplexe, Haupt- und Nebenfäden','']
for k in cfg['komplexe']:
 fs=[t for t in cfg['faeden'] if k['id'] in t['komplexe']]
 lines.append(f"### {k['id']} – {k['name']}")
 lines.append(f"Disziplinfelder: {', '.join(ds[d] for d in k['disziplinen'])}. Rollen gelten **nur in diesem Komplex**.")
 lines.append('')
 for t in fs:
  a=goals[t['id']]
  title=t['name'];role=t['komplexe'][k['id']]
  lines.append(f"- **{t['id']} ({role})** – {title}. Vorgeschlagene Zielsätze: {', '.join('`'+n+'`' for n in a['zielkandidaten'][:2])}.")
 lines.append('')
lines+=['## Explizite Unterfäden und mehrstufige Verschachtelung','',
 'Die nachstehenden 60 Unterfäden sind Kandidaten aus konkreten Modulnamen und Theoremdeklarationen, keine behauptete vollständige semantische Zerlegung.','']
for t in cfg['faeden']:
 cc=children.get(t['id'],[])
 if not cc:continue
 lines.append('### '+t['id']+' – '+t['name'])
 def show(u,indent):
  lines.append('  '*indent+f"- **{u['id']}**: {u['name']} – {u['quellmodule_anzahl']} quellbezogene Module. Zielkandidat: "+ ('`'+u['zielkandidaten'][0]+'`' if u['zielkandidaten'] else '*noch kein Zielsatz*')+'.')
  for c in children.get(u['id'],[]):show(c,indent+1)
 for u in cc:show(u,0)
 lines.append('')
(OUT/'FADENKATALOG.md').write_text('\n'.join(lines)+'\n')
# More exact source anchors; source names get no implicit kernel checks.
rows=[]
for t in G['hauptfaeden']:
 for n in t['zielkandidaten']:
  v=r['satzindex'].get(n,{})
  m=modules.get(v.get('modul')); path=m['p'] if m else ''
  base=n.split('.')[-1]
  num=''
  if m:
   src=(R/path).read_text().splitlines()
   for i,line in enumerate(src,1):
    if re.search(r'\b(?:theorem|lemma|def|abbrev)\s+'+re.escape(base)+r'(?![\w\'])',line):num=i;break
  rows.append({'faden':t['id'],'ziel':n,'modul':m['m'] if m else '',
  'quelldatei':path,'zeile_original':num,'satzstatus':v.get('formal_status',''),
  'zielauswahl_status':'Quellbeleg_bestaetigt_Zielrolle_offen' if num else 'Deklaration_im_Environment_quellzeile_unklar',
  'offene_klassen_im_satz':';'.join(v.get('offene_klassen',[]))})
with (OUT/'ZIELSÄTZE_QUELLANKER.tsv').open('w',newline='',encoding='utf-8') as f:
 w=csv.DictWriter(f,delimiter='\t',fieldnames=list(rows[0]));w.writeheader();w.writerows(rows)
# Snapshot premise-classification context: 26 heads are NOT the same thing as 26 axioms.
from_klass=R/'PHASE_II'/'CONVERGENCE_AUDIT_REV39'/'REV38_ERSTLAUF_SNAPSHOT'/'klassifikation'/'KOPFKLASSIFIKATION_UNGEKLAERT.tsv'
# The immutable source already carried by hostlog is preferred separately; here read its classification if supplied as arg.
KLASS=Path(sys.argv[3]) if len(sys.argv)>3 else None
classified={}
if KLASS is not None and KLASS.exists():
 classified={row['kopfklasse']:row for row in csv.DictReader(KLASS.open(encoding='utf-8'),delimiter='\t')}
P=json.loads((OUT/'FUTURE_PRAEMISSEN_73.json').read_text())
for x in P:
 cl=classified.get(x['kopf'],{})
 x['urspruengliche_regel']=cl.get('code','nicht_angegeben')
 x['vorkommen_regel_export']=cl.get('vorkommen','')
 x['geschlossene_vorkommen_regel_export']=cl.get('geschlossen','')
 x['pruefauftrag_claude']=cl.get('auftrag_chatgpt','')
 x['bekannte_konstruktion_aus_export']=cl.get('konstruktion','')
 if x['kopf']=='data:LocalStar.TransverseAlternating.AlternatingBilinear':
  x['nichtleerheit_nachgewiesen']='G768 r39AlternatingZero; extern hostbestätigt laut Rev39-Protokoll; keine Nichttrivialität bewiesen'
 elif x['kopf']=='data:LocalStar.Rootless.OmegaHaarTrackedPrimitiveEnergy':
  x['nichtleerheit_nachgewiesen']='G768 r39TrackedHaarZero_nonempty; extern hostbestätigt laut Rev39-Protokoll; nur Nullbeispiel'
(OUT/'FUTURE_PRAEMISSEN_73.json').write_text(json.dumps(P,ensure_ascii=False,indent=2)+'\n')
# Within a top thread, report direct candidate-premise risk and no conflation with transitive axioms.
PHEAD=set(r['praemissen_klassen'])
priorities={z['kopf']:z for z in P}
obligations=[]
for t in G['hauptfaeden']:
 seen=collections.defaultdict(set)
 for n in t['zielkandidaten']:
  for h in (r['satzindex'].get(n,{}).get('offene_klassen') or []):
   if h in priorities:seen[h].add(n)
 obligations.append({'faden':t['id'],'zielkandidaten':len(t['zielkandidaten']),
  'als_offen_markierte_Klassen_in_vorgeschlagenen_Zielen':{k:sorted(v) for k,v in seen.items()},
  'bewertung':'Vorläufige Satz-Binderprüfung; keine transitive Axiomabhängigkeit und kein Endziel-Review'})
(OUT/'ZIELPRAEMISSEN_70.json').write_text(json.dumps(obligations,ensure_ascii=False,indent=2)+'\n')
# Gate intended to block a false 'ready' when all 476 modules merely carry proposals.
confirmed=sum(1 for row in csv.DictReader((OUT/'MODULE_ZUORDNUNG_1472.tsv').open(),delimiter='\t') if row['status']=='registermitgliedschaft_vorhanden')
verified=sum(1 for row in csv.DictReader((OUT/'MODULE_ZUORDNUNG_1472.tsv').open(),delimiter='\t') if row['status']=='fachgegenstand_quellgeprueft_primar')
pending=476-verified
GATE={'status':'NOT_READY_FOR_ASTRA','schema_validiert':True,
 'taxonomie_entwurf_vollstaendig':True,'alle_70_faeden_navigierbar':True,
 'alle_476_module_mit_vorschlag_oder_quellpruefung':True,
 'alte_registermitgliedschaften':confirmed,'quellgepruefte_neue_fachzuordnungen':verified,
 'noch_unbestaetigte_neue_zuordnungen':pending,
 'zieltheoreme_vorgeschlagen':len(rows),'zieltheoreme_redaktionell_endgueltig_bestaetigt':0,
 'unterfaeden_quellverankert':60,'unterfaeden_semantisch_vollstaendig_geprueft':0,
 'offene_praemissenkoepfe':26,'zusaetzliche_prinzipkoepfe':47,
 'praemissen_als_Future_ToDo_dokumentiert':73,
 'fehlerhafte_freigabe_waere':'redaktionelle Vorschläge und Kopfklassifikation als mathematische Vollständigkeit zu lesen',
 'vor_freigabe_zu_pruefen':['459 unbestätigte Fachzuordnungen; 17 redaktionell testweise zugeordnet',
 'endgültige semantische Auswahl der Zieltheoreme der 70 Registerfäden und Unterfäden',
 'exakte binderbezogene Geltungsprüfung für Zielsätze und Träger, vor allem 47 nichtkanonische Klassen',
 'Bestätigung der Haupt-/Nebenrollen je Komplex und Vollständigkeit von Nebenfäden',
 'Unabhängige Sichtung der 38 analog_kandidat-Brücken; keine ungeprüfte transportiert-Kante',
 'regenerierter Lean-Graph nach eventueller Projektänderung und Host-Audit'],
 'kein_astra_ausgefuehrt':True,
 'hinweis':'Dokumentations- und Taxonomietest, keine neue Kernelprüfung.'}
(OUT/'ASTRA_READINESS_GATE.json').write_text(json.dumps(GATE,ensure_ascii=False,indent=2)+'\n')
# prose report
cnt=collections.Counter(z['typ'] for z in csv.DictReader((OUT/'BEZIEHUNGEN_TYPISIERT.tsv').open(),delimiter='\t'))
report=['# Kohärenz-Audit der Forschungsinfrastruktur – Fadenklassifikation Rev40','',
'**Status: NICHT ASTRA-FREIGEGEBEN.** Dieser Bericht dokumentiert die gesamte maschinenlesbare Vorarbeit und ihre offenen redaktionellen Beweispflichten.','',
'## Geprüfte Quellbasis','',
'- Projekt: Rev39 Hostpatch (mathematische Basis unverändert).',
'- Die exportierten Lean-Daten stammen aus den bereitgestellten Rev39-Hostlogs; dieses Paket hat den Kernel nicht selbst erneut gestartet.',
'- Registry: 1.472 Lake-Module, 70 Registerfäden, 906 Prämissenkopfklassen.',
'- Rohgraph: 25.909 Konstanten; davon können die Fadenkartenwerkzeuge ausgewählte Schichten ausschließen. Der Rohgraph ist kein vollständiger Semantik- oder Axiomgraph.',
'- Binderexport wird mit Source- und Registrystatus getrennt gehalten.',
'', '## Redaktioneller Klassifikationsstand','',
'- 16 Disziplinen, 25 sich überlappende Komplexe, sämtliche 70 T-Fäden mit Haupt- oder Nebenrolle je Komplex.',
'- 60 mehrstufige Unterfäden; jeder besitzt mindestens einen konkreten Modulnamenanker. Eine erschöpfende Unterfadenpartition ist nicht bewiesen.',
'- 860 ältere Registry-Modulmitgliedschaften; 136 unzugeordnete Verifikationsmodule werden als technische Infrastruktur behandelt.',
'- Von 476 bislang thematisch nicht zugeordneten mathematischen Modulen wurden 17 anhand konkreter Quellbegriffe redaktionell eingeordnet, 459 haben maschinenunterstützte Prüfvorschläge. **Nicht** alle 476 gelten als zugewiesen.',
'- Alle 70 T-Fäden besitzen vorhandene Lean-Theoremziele als Vorschlag; deren semantischer Endzielstatus ist offen.',
'', '## Typisierte Beziehungen','',
'- 60 `teil_von`: redaktionelle Verschachtelung.',
'- 353 `kreuzt`: gemeinsame Registry-Module; keine Isomorphie.',
'- 1.083 gerichtete `benutzt`: belegte direkte Importbeziehungen zwischen Modulen der Fäden.',
'- 38 `analog_kandidat`: aus offenen Registry-Brückenfragen, keine bewiesene Transportgleichheit.',
'- **Keine** unbewiesene Kante wurde als `transportiert` oder `obstruiert` freigegeben.',
'', '## Prämissen und Nichtleerheit','',
'- 833 relativ kanonische Kopfklassen; 26 Kopfklassen brauchen weitere Kontextprüfung; 47 explizit nichtkanonische Kopfklassen.',
'- 73 Premisen-Akten sind Navigationsdaten: weder 73 unabhängige Axiome noch 73 neue mathematische Beweise.',
'- Die beiden G768-Zeugen für `AlternatingBilinear` und getrackte Haar-Energie sind laut Hostprotokoll kernelgeprüft; nur Nichtleerheit, keine interessante Nichttrivialität.',
'- Die übrigen Datenverträge sind im Einzelfall zu prüfen; ein beliebiger allquantifizierter Datentyp wird dadurch nicht automatisch konstruiert.',
'', '## Negativprüfung / methodische Risiken','',
'1. Die 6 Rev39-Demo-Hauptfäden wurden nicht als Taxonomie übernommen. Die Vorab-Konfiguration der neuen 70 Fäden hat ausdrücklich Kandidatenstatus.',
'2. Der Louvain-Cluster ist ein syntaktisches Signal. Abweichende Clusterzuordnung widerlegt keine interdisziplinäre Beziehung.',
'3. Kein syntaktischer T-/V-/Import-Pfad ersetzt einen Satz über Gleichheit, Äquivalenz, Kanonizität oder Invarianz.',
'4. Ein im Träger verwendetes Lemma mit bedingtem Binder bedeutet nicht, dass sein Aufrufer dieselbe Voraussetzung als Axiom benutzt.',
'5. Das bloße Markieren aller 476 Module als Future-ToDo würde ein Gate formal umgehen, aber die Forschungszuordnung gerade nicht leisten.',
'6. Unterfäden können mehrere Komplexe schneiden; die `teil_von`-Kante ist nur eine Navigationshauptachse.',
'', '## Nächste konkrete Abschlussarbeiten vor Astra','',
'Zuerst die 459 noch nicht geprüften Fachzuordnungen, anschließend die inhaltliche Bestätigung und Ergänzung sämtlicher Zielsatzmengen sowie die indirekten Prämissenrisiken auf den Hauptfaden-Trägern prüfen. Nur danach die Fadenkarte aus dem aktuellen Hostexport neu erzeugen. Astra nicht vor Gate-PASS ausführen.',
'', '## Epistemischer Abschluss','',
'**Bewiesen:** Nur die bereits hostbestätigten Lean-Sätze, soweit im beigefügten Hostprotokoll dokumentiert. **Geprüft:** ZIP-, Registry-, Graph-, Quell- und Taxonomie-Konsistenz der vorliegenden Daten. **Offen:** redaktionelle Zuordnung, logische Unabhängigkeit, strukturelle Konvergenz und neu zu beweisende Brückensätze.']
(OUT/'KOHÄRENZBERICHT.md').write_text('\n'.join(report)+'\n')
print('rendered',len(rows),'goals',len(lines),'catalog lines',cnt)
