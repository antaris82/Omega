import json,collections,csv,sys,os
# Aufruf: classify.py <RESEARCH_REGISTRY.json> <exportverz> <ausgabeverz>
REG=sys.argv[1]; EXP=sys.argv[2]; OUTD=sys.argv[3]; os.makedirs(OUTD,exist_ok=True)
r=json.load(open(REG)); pk=r['praemissen_klassen']
U={k:v for k,v in pk.items() if v.get('kanonizitaet')=='ungeklaert'}
B=[l.split('\t') for l in open(os.path.join(EXP,'binders.tsv'),encoding='utf-8').read().split('\n') if l]
occ=collections.defaultdict(list)
for b in B:
    _,thm,mod,pos,kind,head,dep,inst,depT,t=b
    k=('data:'+head) if kind=='data' else head
    occ[k].append(dict(thm=thm,mod=mod,pos=int(pos),kind=kind,dep=dep=='1',inst=inst=='1',depT=depT=='1',typ=t))
H={}
for l in open(os.path.join(EXP,'heads.tsv'),encoding='utf-8').read().split('\n'):
    f=l.split('\t')
    if len(f)<11: f+=['']*(11-len(f))
    if len(f)<15: f+=['']*(15-len(f))
    H[f[1]]=dict(kind=f[2],struct=f[3]=='true',cls=f[4]=='true',ctors=f[5],ty=f[6],inst=f[7],term=f[8],prf=f[9],res=f[10],hd=f[11]=='true',hf=f[12]=='true',hx=f[13]=='true',bh=f[14])
LOGIC={'And','Or','Not','Iff','Eq','Ne','Exists','LE.le','LT.lt','GE.ge','GT.gt','True','False','HEq','Nonempty','Function.Injective','Function.Surjective','Acc','HasEquiv.Equiv','?','Subsingleton'}
NK={k for k,v in pk.items() if v.get('kanonizitaet')=='nicht_kanonisch'}
def pkind(n,d=0):
    h=H.get(n,{})
    if n in NK: return 'NK'
    if n in LOGIC: return None
    if h.get('res')!='Prop' or h.get('kind') not in ('def','opaque'): return None
    if h.get('term')=='0' and h.get('prf')=='0': return 'PRIN'
    if h.get('hf') and h.get('hx'): return 'FAM'
    if d<4 and h.get('bh') and pkind(h['bh'],d+1): return 'INH:'+h['bh']
    return None
inh=collections.defaultdict(list)
for l in open(os.path.join(EXP,'defheads.tsv'),encoding='utf-8').read().split('\n'):
    f=l.split('\t')
    if len(f)==4: inh[f[3]].append(f[1])
STD={'Sort','Bool','TreeN','TreeZ','Prop','List','Prod','Subtype','Quot','Option','Unit','PUnit','Sum','Sigma','PSigma','Fin','Nat','String','Array'}
def base(k):
    n=k[5:] if k.startswith('data:') else k
    fun=n.startswith('∀→')
    if fun: n=n[2:]
    return n,fun
rows=[]
for k,v in sorted(U.items()):
    n,fun=base(k); h=H.get(n,{}); O=occ.get(k,[])
    src='export'
    if not O:
        src='registry'
        O=[dict(thm=d['satz'],mod='',pos=d.get('position',-1),kind=('data' if k.startswith('data:') else 'prop'),dep=None,inst=False,depT=None,typ=d['typ']) for d in v.get('rev25_review',{}).get('direkte_beispiele',[])]
    logical = (n in LOGIC) or n=='?'
    key_dep = 'dep' if logical else 'depT'
    tot=len(O); par=sum(1 for o in O if o[key_dep]); clo=[o for o in O if o[key_dep] is False]
    insts=sum(1 for o in O if o['inst'])
    konstr=''
    if k.startswith('data:'):
        if tot and insts==tot or h.get('cls'):
            code,stat,why='K-STRUKT','kanonisch_im_geltungsbereich','Typklassen-/Strukturparameter (instanzimplizit bzw. Klasse); kein logischer Prämissengehalt.'
        elif n in STD or fun and n in STD:
            code,stat,why='K-DAT','kanonisch_im_geltungsbereich','Datenparameter eines Standard- bzw. Projekttyps (Funktion/Element); Satz quantifiziert über gegebene Daten.'
        elif n in ('Decidable','DecidableEq','DecidablePred','DecidableRel'):
            code,stat,why='K-DEC','kanonisch_im_geltungsbereich','Entscheidungsverfahren als explizites Datum; konstruktiv zulässige Eingabe. Vakuität nur bei Anwendung auf unentscheidbare Prädikate.'
        elif h.get('kind')=='inductive' and not h.get('struct') and h.get('ctors') not in ('','0'):
            code,stat,why='K-DAT','kanonisch_im_geltungsbereich','Induktiver Datentyp mit Konstruktoren; Datenparameter.'
        elif inh.get(n):
            code,stat,why='K-DAT','kanonisch_im_geltungsbereich','Datenparameter; projektinterne Konstruktion(en) vorhanden.'
            konstr=';'.join(inh[n][:3])+(f' (+{len(inh[n])-3})' if len(inh[n])>3 else '')
        elif h.get('kind')=='def':
            code,stat,why='K-DAT','kanonisch_im_geltungsbereich','Datenparameter eines definierten Typs (Abkürzung/Quotient); Satz quantifiziert über gegebene Daten.'
        else:
            code,stat,why='P-VAK','ungeklaert','Datenparameter ohne gefundene projektinterne Konstruktion: logisch unbedenklich (Allquantor), aber Vakuität nicht ausgeschlossen.'
    else:
        pk_ = pkind(n) if n not in LOGIC else None
        closedPrinciple = pk_=='PRIN'
        if n=='True':
            code,stat,why='K-PAR','kanonisch_im_geltungsbereich','Triviale Voraussetzung.'
        elif closedPrinciple:
            code,stat,why='P-PRIN','ungeklaert','Geschlossene Aussage (nur Typ-/Instanzargumente): globales Prinzip. Beweisen oder als nicht_kanonisch markieren.'
        elif pk_ and pk_.startswith('INH:'):
            code,stat,why='P-FAM','ungeklaert',f'Definitorisch auf ein Prinzip zurückgeführt (Rumpfkopf {pk_[4:]}); erbt dessen Status.'
        elif pk_=='FAM':
            code,stat,why='P-FAM','ungeklaert','Datenparametrisierte Prinzipfamilie: Definitionsrumpf quantifiziert über Funktionsdaten und behauptet Existenz (∀-Funktion … ∃). Je Vorkommen prüfen: Eigenschaft gegebener Daten oder globale Existenzannahme.'
        elif tot and par==tot:
            code,stat,why='K-PAR','kanonisch_im_geltungsbereich',('Logische Form; alle Vorkommen hängen von eigenen Parametern des Satzes ab (auch Typparameter): Voraussetzung über gegebene Daten, keine globale Annahme.' if logical else 'Alle Vorkommen sind Voraussetzungen über eigene Datenparameter des Satzes (Implikation); keine globale Annahme.')
        elif src=='registry':
            code,stat,why='P-MAN','ungeklaert','Nicht im Theoremexport (vermutlich Definitions-/Strukturbinder); manuelle Prüfung der Beispiele.'
        else:
            code,stat,why='P-GESCHL','ungeklaert',f'{len(clo)} von {tot} Vorkommen hängen von keinem Datenparameter ab (geschlossene Instanz bzw. Inline-Prinzip). Diese Vorkommen beweisen oder als nicht_kanonisch markieren; übrige Vorkommen parametrisch.'
    bsp=' | '.join(f"{o['thm']}#{o['pos']}: {o['typ'][:110]}" for o in clo[:4])
    auftrag={'K-STRUKT':'—','K-DAT':'—','K-DEC':'optional: Entscheidbarkeit an Anwendungsstellen nachweisen','K-PAR':'—',
             'P-VAK':'Konstruktion eines Elements liefern (Vakuität ausschließen) oder Datenvertrag als Annahme dokumentieren',
             'P-FAM':'Pro Satz: lokale Daten statt globaler Existenzannahme einsetzen (vgl. complete_of_exists_lift) oder als nicht_kanonisch markieren',
             'P-PRIN':'Aus den Grundlagen beweisen (=> kanonisch) oder nicht_kanonisch markieren',
             'P-GESCHL':'Geschlossene Vorkommen einzeln beweisen und als Hypothese entfernen, sonst nicht_kanonisch',
             'P-MAN':'Beispiele prüfen und nach denselben Regeln einordnen'}[code]
    rows.append(dict(kopfklasse=k,klasse_alt=v.get('klasse',''),code=code,vorschlag=stat,begruendung=why,
        vorkommen=tot,parametrisch=par,geschlossen=len(clo),quelle_vorkommen=src,
        kopf_art=h.get('kind',''),kopf_args=f"typ={h.get('ty','')} inst={h.get('inst','')} term={h.get('term','')} beweis={h.get('prf','')}" if h else '',
        konstruktion=konstr,geschlossene_beispiele=bsp,auftrag_chatgpt=auftrag,
        quellpfad=v.get('quellpfad',''),zeile=v.get('zeile','')))
cols=list(rows[0].keys())
with open(os.path.join(OUTD,'KOPFKLASSIFIKATION_UNGEKLAERT.tsv'),'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,cols,delimiter='\t'); w.writeheader(); w.writerows(rows)
c=collections.Counter(x['code'] for x in rows); print(c)
print(collections.Counter(x['vorschlag'] for x in rows))

# ---- Projektweite geschlossene Voraussetzungen außerhalb nichtkanonischer Köpfe ----
dis={}
dp=os.path.join(EXP,'discharge.tsv')
if os.path.exists(dp):
    for l in open(dp,encoding='utf-8').read().split('\n'):
        f=l.split('\t')
        if len(f)==3: dis[(f[0],f[1])]=f[2]
occ_out=[]
for b in B:
    if b[4]!='prop' or b[6]!='0' or b[5] in NK: continue
    occ_out.append(dict(satz=b[1],modul=b[2],position=b[3],kopf=b[5],
        vorhandener_beweis=dis.get((b[1],b[3]),''),bindertyp=b[9]))
with open(os.path.join(OUTD,'GESCHLOSSENE_VORKOMMEN.tsv'),'w',encoding='utf-8',newline='') as f:
    w=csv.DictWriter(f,['satz','modul','position','kopf','vorhandener_beweis','bindertyp'],delimiter='\t'); w.writeheader(); w.writerows(occ_out)
# ---- Validierung der Regeln am entschiedenen Bestand ----
def rule(k):
    n,fun=base(k); O=occ.get(k,[])
    if k.startswith('data:'): return 'data'
    p=pkind_noNK(n) if n not in LOGIC else None
    if p: return 'P-'+p.split(':')[0]
    if not O: return 'P-MAN'
    logical=(n in LOGIC) or n=='?'; kd='dep' if logical else 'depT'
    par=sum(1 for o in O if o[kd]); return 'K-PAR' if par==len(O) else 'P-GESCHL'
def pkind_noNK(n,d=0):
    h=H.get(n,{})
    if n in LOGIC: return None
    if h.get('res')!='Prop' or h.get('kind') not in ('def','opaque'): return None
    if h.get('term')=='0' and h.get('prf')=='0': return 'PRIN'
    if h.get('hf') and h.get('hx'): return 'FAM'
    if d<4 and h.get('bh') and pkind_noNK(h['bh'],d+1): return 'INH:'+h['bh']
    return None
val={}
for st in ('nicht_kanonisch','kanonisch_im_geltungsbereich'):
    ks=[k for k,v in pk.items() if v.get('kanonizitaet')==st]
    val[st]=dict(collections.Counter(rule(k) for k in ks))
json.dump(dict(validierung=val,ungeklaert=dict(collections.Counter(x['code'] for x in rows)),
               geschlossene_vorkommen=len(occ_out)),open(os.path.join(OUTD,'KLASSIFIKATION_UEBERSICHT.json'),'w'),ensure_ascii=False,indent=1)
print('geschlossene Vorkommen ausserhalb NK:',len(occ_out)); print('Validierung',val)
