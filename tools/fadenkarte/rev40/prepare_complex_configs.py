#!/usr/bin/env python3
"""Create 25 provisional per-complex fadenkarte configs; no scientific claims."""
import json,sys
from pathlib import Path
O=Path(sys.argv[1]);c=json.loads((O/'FADEN_TAXONOMIE.json').read_text());t=json.loads((O/'FADEN_ZIELE_KANDIDAT.json').read_text());out=O/'KOMPLEX_KONFIG_KANDIDAT';out.mkdir(exist_ok=True)
tg={x['id']:x['zielkandidaten'] for x in t['hauptfaeden']}
for k in c['komplexe']:
 mains=[x for x in c['faeden'] if x['komplexe'].get(k['id'])=='haupt']
 sides=[x for x in c['faeden'] if x['komplexe'].get(k['id'])=='neben']
 assert mains
 config={'hinweis':'REDAKTIONELLER KANDIDAT – KEINE ASTRA FREIGABE. Die Ziele sind Environment-bestätigt, aber noch nicht semantisch freigegeben.',
  'ausgeschlossene_schichten':['Verification','Pending'],'basisschichten':['Foundation'],
  'kantenschwelle':50,
  'hauptfaeden':[{'id':x['id'],'name':x['name'],'ziele':tg[x['id']]} for x in mains],
  'komplex':k['id'],'nebenfaeden_als_kontext':[{'id':x['id'],'rolle':'neben'} for x in sides],
  'binderexport':'binders.tsv'}
 (out/(k['id']+'.json')).write_text(json.dumps(config,ensure_ascii=False,indent=2)+'\n')
print('PASS 25 per-Komplex Vorschlagskonfigurationen')
