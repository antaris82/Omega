#!/usr/bin/env python3
"""Lesefilter der zentralen Forschungsregistry; kein Audit, keine Statusänderung."""
import argparse
import csv
import json
import sys
from pathlib import Path

ROOT = Path(__file__).resolve().parents[1]
parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--bereich", choices=["praemissen", "faeden", "bruecken", "karten", "restpflichten", "vertraege", "module", "saetze", "klassen", "alle"], default="praemissen")
parser.add_argument("--status", choices=["kandidat", "kernelgeprueft", "integriert"])
parser.add_argument("--kanonizitaet", choices=["kanonisch_im_geltungsbereich", "nicht_kanonisch", "ungeklaert", "nicht_anwendbar"])
parser.add_argument("--offen", action="store_true", help="nicht_kanonische oder ungeklärte Voraussetzungen")
parser.add_argument("--faden", help="T-ID, z.B. T37")
parser.add_argument("--suche", help="Textsuche in den Originaleinträgen")
parser.add_argument("--art", help="Exakter Prämissenkopf, z.B. TreeR.ChoiceNN")
parser.add_argument("--familie", help="Kategoriefilter der Prämissenklassen")
parser.add_argument("--satz", help="Vollständiger Satzname oder letzter Name")
parser.add_argument("--konstante", help="Konstante direkt im Hypothesen-/Datenbindertyp (nicht im Beweis)")
parser.add_argument("--binder-suche", help="Text im Bindertyp oder Bindername")
parser.add_argument("--binder-kanonizitaet", choices=["kanonisch_im_geltungsbereich", "nicht_kanonisch", "ungeklaert"], help="Nur konkrete Einzelfallentscheidung; ohne ausdrückliche Einzelfallentscheidung ungeklärt")
parser.add_argument("--kopf-kanonizitaet", choices=["kanonisch_im_geltungsbereich", "nicht_kanonisch", "ungeklaert"], help="Klassentriage des Binderkopfes unabhängig von der Einzelfallentscheidung")
parser.add_argument("--review-rolle", help="Exakte Rev25-Reviewrolle der Klasse bzw. des konkreten Binders")
parser.add_argument("--details", action="store_true", help="Quellkopf, Voraussetzungen und vollständigen Geltungsbereich anzeigen")
a = parser.parse_args()
if a.bereich=="praemissen" and (a.satz or a.art or a.konstante or a.binder_suche or a.familie or a.binder_kanonizitaet or a.kopf_kanonizitaet or a.review_rolle): a.bereich="saetze"
r = json.loads((ROOT / "RESEARCH_REGISTRY.json").read_text())
p = {x["id"]: x for x in r["premise_watchlist"]}
cards = [c for group in ("threads", "bridge_hypotheses", "premise_watchlist") for x in r[group] for c in x.get("phase_ii", [])]
groups = {"praemissen": list(p.values()), "faeden": r["threads"], "bruecken": r["bridge_hypotheses"], "karten": cards, "restpflichten": [x for c in cards for x in c.get("open_subclaims", [])], "vertraege": r["legacy_mapping"], "module": r["modules"]}
classes = r.get("praemissen_klassen", {})
mods = {x["m"]: x for x in r["modules"]}
groups["saetze"] = [dict(x, id=n, decl=n, threads=mods[x["modul"]].get("threads", [])) for n,x in r.get("satzindex", {}).items()]
groups["klassen"] = [dict(x, id=h, decl=h) for h,x in classes.items()]

def matching_binders(x):
    return [b for b in x.get("binder", [])
            if (not a.art or b["klasse"]==a.art)
            and (not a.familie or classes[b["klasse"]]["klasse"]==a.familie)
            and (not a.konstante or a.konstante in b["konstanten"])
            and (not a.binder_suche or a.binder_suche.casefold() in (b["binder"]+" "+b["typ"]).casefold())
            and (not a.binder_kanonizitaet or b.get("kanonizitaet", "ungeklaert")==a.binder_kanonizitaet)
            and (not a.kopf_kanonizitaet or classes[b["klasse"]]["kanonizitaet"]==a.kopf_kanonizitaet)
            and (not a.review_rolle or b.get("rev25_review",{}).get("rolle")==a.review_rolle)]

def selected():
    for group in groups if a.bereich == "alle" else [a.bereich]:
        for x in groups[group]:
            if a.satz and (group != "saetze" or not (x["id"]==a.satz or x["id"].endswith("."+a.satz))): continue
            if a.art or a.familie or a.konstante or a.binder_suche or a.binder_kanonizitaet or a.kopf_kanonizitaet or a.review_rolle:
                if group == "saetze":
                    if not matching_binders(x): continue
                elif group == "klassen":
                    if a.konstante or a.binder_suche or a.binder_kanonizitaet or (a.kopf_kanonizitaet and x["kanonizitaet"]!=a.kopf_kanonizitaet) or (a.review_rolle and x.get("rev25_review",{}).get("rolle")!=a.review_rolle) or (a.art and x["id"]!=a.art) or (a.familie and x["klasse"]!=a.familie): continue
                else: continue
            if a.status and x.get("formal_status") != a.status: continue
            if a.kanonizitaet and x.get("kanonizitaet") != a.kanonizitaet: continue
            if a.offen and x.get("kanonizitaet") not in ("nicht_kanonisch", "ungeklaert"): continue
            ts = x.get("threads", x.get("to", []))
            if a.faden and a.faden not in ts and a.faden != x.get("id"): continue
            if a.suche and a.suche.casefold() not in json.dumps(x, ensure_ascii=False).casefold(): continue
            yield group, x
rows = list(selected())
if a.details:
    for group,x in rows:
        print(f"\n{group}: {x.get('id')} {x.get('decl', x.get('title', x.get('m', '')))} / {x.get('formal_status','Inventar')} / {x.get('kanonizitaet','-')}")
        for k in ("formal_scope", "voraussetzungen", "kanonizitaet_begruendung", "offene_voraussetzungen", "offene_praemissen_ids", "naechster_schritt", "next_step", "anschlussfrage", "modulname", "quellpfad", "line", "quellkontext", "quellkopf", "aktuelle_satzanker"):
            if x.get(k): print(f"{k}: {x[k]}")
        if group=="saetze":
            print("Modul:", x["modul"], "| Quelle:", mods[x["modul"]]["p"])
            print("Bindererfassung:", x["binder_erfassung"])
            if x.get("typ"): print("Satztyp:", x["typ"])
            if not x.get("binder"): print("Keine Binderzeile vorhanden; Abdeckungsstatus beachten.")
            for b in matching_binders(x):
                c=classes[b["klasse"]]
                suffix=" [Typ gekürzt]" if b.get("typ_gekuerzt") else ""
                print(f"  {b['art']} {b['binder']} : {b['typ']}{suffix} | {b['klasse']} | Einzelfall: {b.get('kanonizitaet', 'ungeklaert')} | Kopftriage: {c['kanonizitaet']}")
                print("    "+c["begruendung"])
                if b.get("begruendung"): print("    Einzelfall:", b["begruendung"])
                if b.get("rev25_review"): print("    Reviewrolle:", b["rev25_review"]["rolle"])
                if b.get("rev26_review"): print("    Rev26-Vertrag:", b["rev26_review"]["begruendung"])
                if b.get("rev27_review"): print("    Rev27-Redundanz:", b["rev27_review"]["grund"])
                if b.get("rev27_vertragsreferenz"): print("    Rev27-Vertragsprofil:", b["rev27_vertragsreferenz"])
                if b.get("rev28_vertragsreferenz"): print("    Rev28-Vertragsprofil:", b["rev28_vertragsreferenz"])
            print("Offene Klassen:", ", ".join(x.get("offene_klassen",[])))
            if x.get("watch_ids"):
                print("Watchlist:", ", ".join(x["watch_ids"]))
                for wid in x["watch_ids"]:
                    if wid in p: print("   ", wid, p[wid].get("kanonizitaet_begruendung", ""), "|", p[wid].get("naechster_schritt", ""))
        if group=="klassen":
            for key in ("klasse","anzahl_saetze_snapshot","anzahl_saetze_aktueller_export","begruendung","quellpfad","zeile","quellausschnitt","watch_navigation","rev25_review","rev26_review","rev27_review","rev28_review"):
                if key in x: print(f"{key}: {x[key]}")
        for i in x.get("offene_praemissen_ids", []):
            if i in p: print(i, p[i]["kanonizitaet_begruendung"])
else:
    w = csv.writer(sys.stdout, delimiter="\t", lineterminator="\n")
    w.writerow(["Bereich", "ID", "Name", "Formalstatus", "Kanonizitaet", "Offene_Praemissen", "Begruendung"])
    for g,x in rows:
        if g=="saetze":
            w.writerow([g,x["id"],x["modul"],x.get("formal_status","Inventar"),x["kanonizitaet"],",".join(x.get("offene_klassen",[])),x.get("binder_erfassung","")]); continue
        if g=="klassen":
            w.writerow([g,x["id"],x["klasse"],"Klassentriage",x["kanonizitaet"],x.get("anzahl_saetze_aktueller_export",x.get("anzahl_saetze_snapshot")),x["begruendung"]]); continue
        w.writerow([g, x.get("id"), x.get("decl",x.get("title",x.get("m",x.get("source",x.get("claim",""))))),x.get("formal_status","Inventar"),x.get("kanonizitaet","-"),",".join(x.get("offene_praemissen_ids",[])),x.get("kanonizitaet_begruendung","")])
print(f"{len(rows)} Einträge", file=sys.stderr)
