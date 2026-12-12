#!/usr/bin/env python3
"""Rein mechanischer Binderexport. Keine Kanonizität aus Syntax behaupten."""
import argparse
import collections
import json
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]

def prepare(path):
    exporter = (ROOT / 'tools/export/ExportDeps_All.lean').read_text()
    prefix, sep, _ = exporter.partition('\ndef exportKindOf ')
    if not sep: raise ValueError('Exporter-Praefix nicht gefunden')
    path.write_text(prefix + '\n' + (ROOT / 'tools/PremiseIndexBody.lean.in').read_text())

def read_export(path, registry):
    modules = {m['m']: m for m in registry['modules']}
    seen_modules, records, expected = set(), {}, None
    for line in path.read_text().splitlines():
        if line.startswith('M\t'):
            _, m = line.split('\t')
            if m in seen_modules: raise ValueError(f'Doppeltes Modul: {m}')
            seen_modules.add(m)
        elif line.startswith('T\t'):
            _, n, m, internal, sig, cs = line.split('\t')
            if n in records or m not in modules or internal not in ('true','false'):
                raise ValueError(f'Ungültige Satzzeile: {n} {m}')
            records[n] = dict(modul=m, intern=(internal == 'true'), typ=sig,
                              typ_konstanten=cs.split(',') if cs else [], binder=[], binder_erfassung='alle_aeusseren_binder')
        elif line.startswith('B\t'):
            _, n, i, kind, binder, head, cs, ty = line.split('\t')
            b = records[n]['binder']
            if int(i) != len(b) + 1 or kind not in ('hyp','inst','data'):
                raise ValueError(f'Ungültiger Binder: {n} {i}')
            key = 'data:' + head if kind == 'data' else head
            b.append(dict(position=int(i), art=kind, binder=binder, klasse=key, kopf=head,
                          konstanten=cs.split(',') if cs else [], typ=ty))
        elif line.startswith('THEOREMS '):
            if expected is not None: raise ValueError('Doppelte Abschlusszeile')
            expected = int(line.split()[1])
        elif line.startswith(('error:','error(')) or 'declaration uses `sorry`' in line:
            raise ValueError(line)
    if seen_modules != set(modules) or expected != len(records):
        raise ValueError(f'Export unvollständig: {len(seen_modules)} Module; {len(records)}/{expected} Sätze')
    return records

def read_environment(path):
    """Konstantenart und Modul aus dem tatsächlichen Umgebungsexport (C-Zeilen)."""
    env = {}
    for line in path.read_text().splitlines():
        if line.startswith('C\t'):
            f = line.split('\t'); env[f[1]] = (f[2], f[3])
    return env

def merge(registry, records, host_confirmed=False, env=None):
    """Merge after a separately confirmed host build; doesn't promote new claims to integrated."""
    old = registry['satzindex']; classes = registry['praemissen_klassen']
    mods = {m['m']: m for m in registry['modules']}
    missing = set(old) - set(records)
    # Host-Patch R253: alte statische Anker, die der tatsächliche Export als Nicht-theorem-Konstante
    # im selben Modul bestätigt (z. B. Prop-Definitionen), werden unverändert und gekennzeichnet
    # beibehalten; jeder andere fehlende Name bricht weiterhin ab.
    env = env or {}
    retained = {n for n in missing if n in env and env[n][0] != 'theorem' and env[n][1] == old[n].get('modul')}
    if missing - retained: raise ValueError(f'Alte Satznamen fehlen; erst aufklären: {sorted(missing - retained)[:10]}')
    counts = collections.defaultdict(set)
    for n,t in records.items():
        prev = old.get(n, {})
        same_type = prev.get('typ') == t.get('typ') and prev.get('modul') == t['modul']
        # Host-Patch R253: ein bisher nur statisch (Quellkopf) erfasster Satz im unveränderten Modul
        # erhält erstmals seinen elaborierten Typ. Kuratierte Satzentscheidungen bleiben erhalten und
        # werden markiert; Binderentscheidungen werden nur bei identischem Typ übertragen.
        static_prev = bool(prev) and prev.get('modul') == t['modul'] and not same_type and \
            prev.get('binder_erfassung', 'alle_aeusseren_binder') != 'alle_aeusseren_binder'
        same_decl = same_type or static_prev
        if static_prev:
            t['typ_vorher_statisch'] = prev.get('typ')
            t['statusuebernahme'] = 'R253-Host: erstmals elaborierter Typ; Satzstatus und Kanonizität aus statischem Quellanker übernommen; elaborierte Binder erneut prüfen.'
        # Keep unresolved historical review duties on every subsequent export.
        # A fresh elaboration is not evidence that the earlier semantic review was done.
        if not static_prev:
            for k in ('typ_vorher_statisch','statusuebernahme'):
                if k in prev: t[k] = prev[k]
        for k in ('watch_ids','watch_bedingungen','formal_scope','kanonizitaetspruefung','rev25_blocker','rev25_pruefhinweis','rev27_review','rev28_review'):
            if same_decl and k in prev: t[k] = prev[k]
        if same_type:
            prior = {b.get('position'):b for b in prev.get('binder',[])}
            for b in t['binder']:
                pb=prior.get(b['position'],{})
                if all(pb.get(k)==b[k] for k in ('art','klasse','typ')):
                    for k in ('kanonizitaet','begruendung','watch_ids','einzelfall_status','rev25_review','rev26_review','rev27_review','rev27_vertragsreferenz','rev28_review','rev28_vertragsreferenz'):
                        if k in pb: b[k]=pb[k]
        t['rolle'] = 'technik' if mods[t['modul']]['layer']=='Verification' else 'mathematik'
        for b in t['binder']:
            key=b['klasse']; counts[key].add(n)
            if key not in classes:
                classes[key]=dict(klasse='neue_voraussetzungsart',kanonizitaet='ungeklaert',
                                  begruendung='Neuer Kopf oder gewöhnlicher Datenparameter: konkreten Typ und Verwendung prüfen.')
        if t['rolle']=='technik':
            t['kanonizitaet']='nicht_anwendbar'; continue
        # Class-head triage is a search hint, not a proof that the particular binder
        # is fulfilled, necessary, or canonical. Preserve scoped decisions for
        # identical elaborated signatures; changed dependencies still require review.
        blockers = sorted({b['klasse'] for b in t['binder'] if b.get('kanonizitaet')=='nicht_kanonisch'})
        pending = sorted({b['klasse'] for b in t['binder'] if b.get('kanonizitaet','ungeklaert')=='ungeklaert'})
        if same_decl and prev.get('formal_status') in ('kernelgeprueft','integriert'):
            for k in ('formal_status','kanonizitaet','offene_klassen','formal_scope'):
                if k in prev: t[k]=prev[k]
        else:
            t['formal_status']='kernelgeprueft' if host_confirmed else 'kandidat'
            t['kanonizitaet']='nicht_kanonisch' if blockers else 'ungeklaert'
            if static_prev and t['kanonizitaet']=='ungeklaert' and prev.get('kanonizitaet') not in (None,'ungeklaert'):
                t['kanonizitaet']=prev['kanonizitaet']
            t['offene_klassen']=sorted(set(blockers+pending))
            t.setdefault('formal_scope','Mechanisch erfasster Satztyp; semantische Geltungsprüfung offen.')
    for h,c in classes.items(): c['anzahl_saetze_aktueller_export']=len(counts[h])
    for n in sorted(retained):
        e = dict(old[n]); e['host_konstantenart'] = env[n][0]
        e['host_export_hinweis'] = 'Hostexport: Konstante vorhanden, keine theorem-Deklaration; statischer Anker unverändert beibehalten.'
        records[n] = e
    # Watch references stay as navigation; update exact links to the new binder rows.
    links=collections.defaultdict(list)
    for p in registry['premise_watchlist']:
        hits=[n for n,t in records.items() if t['modul']==p['modulname'] and n.rsplit('.',1)[-1]==p['decl'].rsplit('.',1)[-1]]
        p['satzindex_refs']=hits
        p['praemissenklassen_kandidaten']=sorted({b['klasse'] for n in hits for b in records[n]['binder']})
        for n in hits:
            ids=records[n].setdefault('watch_ids',[])
            if p['id'] not in ids: ids.append(p['id'])
            for b in records[n]['binder']:links[b['klasse']].append(p['id'])
    for h,ps in links.items():classes[h]['watch_navigation']=sorted(set(ps))
    registry['satzindex']=records
    st=collections.Counter((t.get('formal_status','nicht_anwendbar'),t['kanonizitaet']) for t in records.values())
    registry['meta']['praemissen_index']['aktueller_vollscan']={'saetze':len(records)-len(retained),'beibehaltene_nichtsatz_anker':sorted(retained),'binder':sum(len(t['binder']) for t in records.values()),'klassen':len(counts),'statuszahlen':{f'{a}/{b}':n for (a,b),n in st.items()},'scope':'Alle theorem-Deklarationen einschließlich interner, alle äußeren Binder; kein semantisches Entfalten der in Typen. Neue Sätze werden nur nach expliziter Hostbestätigung kernelgeprüft, nicht automatisch integriert.'}
    sm=collections.defaultdict(collections.Counter)
    for t in records.values(): sm[t['modul']][t.get('formal_status','nicht_anwendbar')]+=1
    for m in registry['modules']: m['satzindex_statuszahlen']=dict(sm[m['m']])
    return registry

def main():
    p=argparse.ArgumentParser(description=__doc__)
    p.add_argument('--prepare',type=Path)
    p.add_argument('--export',type=Path)
    p.add_argument('--host-confirmed',action='store_true',help='Nur nach separat bestandenem Hostbuild und Axiomprüfung des gesamten Exportumfangs')
    p.add_argument('--output',type=Path,help='Optionaler aktualisierter Registry-Entwurf; überschreibt nicht das Original')
    p.add_argument('--environment',type=Path,help='Tatsächlicher Umgebungsexport (C-Zeilen) zur Klärung alter Nicht-theorem-Anker')
    a=p.parse_args()
    if a.prepare:
        prepare(a.prepare); return
    if not a.export: p.error('--prepare oder --export erforderlich')
    r=json.loads((ROOT/'RESEARCH_REGISTRY.json').read_text()); ts=read_export(a.export,r)
    binders=collections.Counter(b['art'] for t in ts.values() for b in t['binder'])
    print(f'{len(ts)} Sätze, {dict(binders)}, {len({b["klasse"] for t in ts.values() for b in t["binder"]})} Kopfklassen')
    if a.output:
        if a.output.resolve()==(ROOT/'RESEARCH_REGISTRY.json').resolve(): p.error('Originalregistry nicht überschreiben')
        env = read_environment(a.environment) if a.environment else None
        a.output.write_text(json.dumps(merge(r,ts,a.host_confirmed,env),ensure_ascii=False,indent=2)+'\n')

if __name__=='__main__':main()
