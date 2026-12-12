"""Prüft die Forschungsbelege und berechnet die Modulübersicht aus dem Rev10-Hostexport."""
import os
import csv
import hashlib
import io
import json
import re
import zipfile
from collections import Counter, defaultdict, deque
from pathlib import Path

HERE = Path(__file__).resolve().parent
ROOT = HERE.parent
HOST_ZIP = Path(os.environ["CNNA_REV10_HOST_ZIP"]) if "CNNA_REV10_HOST_ZIP" in os.environ else None
ENV_MEMBER = "HOST_RUN_REV10/CLEAN_HOST_LOGS/environment_export.log"
ENV_HASH = "fdad5b409304b5a472a056d1fb67d7ec88e265ad2f2fa193105ce52b61edb726"
HOST_HASH = "d2b304f2c965ebb316c40e76eb0ac040eb704bd8d572321120bd8691811e1e52"


def digest(data):
    return hashlib.sha256(data).hexdigest()


def export():
    assert digest(HOST_ZIP.read_bytes()) == HOST_HASH
    with zipfile.ZipFile(HOST_ZIP) as z:
        assert z.testzip() is None
        data = z.read(ENV_MEMBER)
        assert digest(data) == ENV_HASH
    constants, modules = {}, set()
    for row in csv.DictReader(io.StringIO(data.decode()), delimiter="\t"):
        name = row["name"]
        if row["record"] == "M":
            assert name == row["module"] and name not in modules
            modules.add(name)
        else:
            assert row["record"] == "C" and name not in constants
            constants[name] = row
    return constants, modules


def census(registry, constants, modules):
    by_name = {m["m"]: m for m in registry["modules"] if m["m"] in modules}
    by_id = {m["id"]: m for m in by_name.values()}
    assert modules == set(by_name)
    parents = {m["id"]: set(m["deps"]) for m in by_name.values()}
    children = defaultdict(set)
    layers = defaultdict(Counter)
    for child, deps in parents.items():
        for dep in deps:
            children[dep].add(child)
    # Unabhängige Tiefenberechnung. Ein Rücksprung in einen aktiven Pfad scheitert.
    depth = {}
    def visit(i, active):
        assert i not in active, ("Importzyklus", i)
        if i not in depth:
            depth[i] = max((1 + visit(j, active | {i}) for j in parents[i]), default=0)
        return depth[i]
    for i in parents:
        assert visit(i, set()) == by_id[i]["depth"]
    kinds, edges = Counter(), Counter()
    totals = defaultdict(Counter)
    family = {m["m"]: m["layer"] for m in by_name.values()}
    for name, row in constants.items():
        m, k = row["module"], row["kind"]
        counts = totals[m]
        kinds[k] += 1
        counts["constants"] += 1
        counts["theorems"] += k == "theorem"
        counts["internal"] += row["internal"] == "true"
        typ, val = set(row["typeDeps"].split()), set(row["valueDeps"].split())
        assert typ <= constants.keys() and val <= constants.keys()
        counts["type"] += len(typ)
        counts["value"] += len(val)
        edges["type"] += len(typ)
        edges["value"] += len(val)
        edges["union"] += len(typ | val)
        for dep in typ | val:
            if constants[dep]["module"] != m:
                edges["between_modules_union"] += 1
                if family[constants[dep]["module"]] != family[m]:
                    edges["between_layers_union"] += 1
    table = io.StringIO()
    w = csv.writer(table, delimiter="\t", lineterminator="\n")
    w.writerow(["Modul_ID","Modul","Quelldatei","Schicht","Scope_D_O","Importtiefe","Direkte_Importe","Importeure","Math_Blatt","Konstanten","Theoreme","Interne_Namen","Direkte_Typkanten","Direkte_Wertkanten"])
    for i, m in sorted(by_id.items()):
        layer, c = m["layer"], totals[m["m"]]
        technical = {"Verification","Pending"}
        math_leaf = layer not in technical and not any(by_id[j]["layer"] not in technical for j in children[i])
        l = layers[layer]
        l["modules"] += 1
        l["constants"] += c["constants"]
        l["theorems"] += c["theorems"]
        l["leaf"] += not children[i]
        l["math_leaf"] += math_leaf
        w.writerow([i,m["m"],m["p"],layer,m["scope"],depth[i],len(parents[i]),len(children[i]),int(math_leaf),c["constants"],c["theorems"],c["internal"],c["type"],c["value"]])
    stats = dict(modules=len(modules), constants=len(constants), kinds=dict(sorted(kinds.items())), edges=dict(sorted(edges.items())), import_edges=sum(map(len,parents.values())), roots=sum(not s for s in parents.values()), max_depth=max(depth.values()), leaves=sum(not children[i] for i in parents), math_leaves=sum(l["math_leaf"] for l in layers.values()), by_layer={k:dict(sorted(v.items())) for k,v in sorted(layers.items())})
    return stats, table.getvalue()


def check_cards(r, env):
    src = {m["m"]: (m["id"],m["p"]) for m in r["modules"]}
    t, p, b = ({o["id"]: o for o in r[k]} for k in ("threads","premise_watchlist","bridge_hypotheses"))
    seen, edges, refs = set(), set(), set()
    for owner, record in {**t,**p,**b}.items():
        for card in record.get("phase_ii",[]):
            fid = card["id"]
            assert fid.startswith(owner + ".") and fid not in seen
            seen.add(fid)
            assert card["formal_status"] and card["scope"] and card["proof"] and card["countercheck"] and card["next_step"]
            assert set(card["threads"]) <= t.keys() and set(card["bridges"]) <= b.keys() and set(card["premises"]) <= p.keys()
            assert owner in card["bridges"] + card["threads"] + card["premises"]
            for group, index in (("threads",t),("bridges",b),("premises",p)):
                for target in card[group]:
                    assert fid in index[target]["phase_ii_refs"]
            local_nodes = set()
            for a in card["anchors"]:
                name = a["name"]
                z = env[name]
                assert (z["module"], z["kind"], z["typeHash"], z["valueHash"]) == (a["module"], a["kind"], a["type_hash"], a["value_hash"])
                assert src[a["module"]] == (a["module_id"],a["path"])
                line = (ROOT/a["path"]).read_text().splitlines()[a["line"]-1].strip()
                assert line == a["source_head"] and a["source_head"]
                assert re.search(r"\b(theorem|lemma|def|abbrev|inductive|structure|class|instance|opaque)\b",line), (name,line)
                assert name.rsplit(".",1)[-1] in line or name in line, (name,line)
                local_nodes.add(name)
                refs.add(name)
            assert local_nodes
            for e in card["export_edges"]:
                n, field, dep = e["source"], e["field"], e["target"]
                assert n in local_nodes and field in ("typeDeps","valueDeps") and dep in env[n][field].split(), e
                edges.add((n,field,dep))
            assert card["export_edges"]
    for index in (t,p,b):
        for item in index.values():
            assert set(item.get("phase_ii_refs",[])) <= seen
    return {"cards":len(seen),"unique_anchors":len(refs),"unique_cited_term_or_type_edges":len(edges)}


def dependency_probe(constants, start, goal):
    assert start in constants and goal in constants
    queue = deque([start])
    previous = {start: None}
    while queue and goal not in previous:
        node = queue.popleft()
        for kind in ("typeDeps","valueDeps"):
            for dep in constants[node][kind].split():
                if dep not in previous:
                    previous[dep] = node, kind
                    queue.append(dep)
    if goal not in previous:
        return dict(source=start, target=goal, reached_including_source=len(previous), witness=None)
    edges = []
    node = goal
    while previous[node]:
        parent, kind = previous[node]
        edges.append(dict(source=parent, field=kind, target=node))
        node = parent
    return dict(source=start, target=goal, witness=list(reversed(edges)))


def check_models():
    items = json.loads((HERE/"MODELLPRUEFUNGEN.json").read_bytes())
    paths = {p.name:p for p in (HERE/"modelle").glob("*.py")}
    assert set(items["programme"]) == set(paths)
    for name, log in items["programme"].items():
        assert log["exit"] == 0 and log["stdout_json"]
        assert digest(paths[name].read_bytes()) == log["sha256"]


def check_original():
    original = HERE / "BASIS_MANIFEST_REV10.tsv"
    originals = list(csv.DictReader(original.read_text().splitlines(),delimiter="\t"))
    changed = set()
    relocation_file = HERE / "LEGACY_ROOT_EVIDENCE" / "ROOT_RELOCATIONS.tsv"
    relocations = list(csv.DictReader(relocation_file.open(), delimiter="\t"))
    frozen_root = {it["path"]: it["sha256"] for it in originals if "/" not in it["path"]}
    retained_root = {"CLEAN_HOST_CHECK.sh", "CLEAN_VERIFY.py", "RESEARCH_REGISTRY.json", "lake-manifest.json", "lakefile.toml", "lean-toolchain"}
    bound = {r["original_path"]: r for r in relocations if r["rev10_sha256"]}
    assert len({r["original_path"] for r in relocations}) == len(relocations)
    assert set(bound) == set(frozen_root) - retained_root
    for r in relocations:
        name = r["original_path"]
        assert Path(name).name == name and not (ROOT / name).exists(), name
        assert r["retained_path"] == "PHASE_II/LEGACY_ROOT_EVIDENCE/" + name
        assert digest((ROOT / r["retained_path"]).read_bytes()) == r["sha256"], name
        assert r["rev10_sha256"] == frozen_root.get(name, ""), name
    for it in originals:
        path = ROOT / (bound[it["path"]]["retained_path"] if it["path"] in bound else it["path"])
        assert path.is_file(), it["path"]
        if digest(path.read_bytes()) != it["sha256"]:
            changed.add(it["path"])
    known = {"RESEARCH_REGISTRY.json","CLEAN_VERIFY.py","README_CLEAN.md","lakefile.toml","tools/export/PROJECT_MODULES.tsv","tools/export/ExportDeps_All.lean","tools/LocalStarCoreImports.lean","CLEAN_HOST_CHECK.sh"}
    fixes = json.loads((ROOT / "PHASE_III/Phase3_0020/WARNING_REMEDIATION.json").read_text())["files"]
    permitted = {"Interfaces/LocalGlobalBridge/Rootless_Global/G704HaarPointFormBound.lean"}
    for item in originals:
        if item["path"] in permitted:
            record = fixes[item["path"]]
            assert record["before"] == item["sha256"]
            assert record["after"] == digest((ROOT/item["path"]).read_bytes())
    # Exact HOST_0200 tooling patch; retain the Rev10 input hash unchanged.
    layer = "SOLL_REFACTOR/tools/p15/check_layers.py"
    assert next(item["sha256"] for item in originals if item["path"] == layer) == "015cf66020bdf9da2281d465fd28a4bf8876c3a191af3299619e558cc578ed60"
    assert digest((ROOT/layer).read_bytes()) == "ebaccc5677bff15c9c35e99cac3b76b537915fdb86a50f5712da5207484ce354"
    assert changed == known | permitted | {layer}, changed
    return len(originals)


def main():
    if not __debug__:
        raise RuntimeError("Zur Prüfung Python ohne -O ausführen.")
    check_models()
    r = json.loads((ROOT/"RESEARCH_REGISTRY.json").read_bytes())
    assert r["meta"]["revision"] >= 16
    if HOST_ZIP is None:
        print("INFO external Rev10 host export not rechecked; source manifest checks retained")
        print("PASS comparison with Rev10 manifest.",check_original(),"input files checked.")
        return
    env, modules = export()
    stats, table = census(r,env,modules)
    assert (HERE/"MODULABDECKUNG.tsv").read_bytes() == table.encode()
    phase = r["meta"]["phase_ii"]
    assert stats == phase["corpus"] and check_cards(r,env) == phase["verified_references"]
    layer_ids = {a["module_id"] for group in ("threads","premise_watchlist","bridge_hypotheses") for item in r[group] for card in item.get("phase_ii",[]) for a in card["anchors"]}
    listed = {m for item in r["threads"] for m in item["modules"]}
    assert phase["source_depth"]["anchor_modules"] == len(layer_ids)
    assert phase["source_depth"]["anchor_modules_outside_those_lists"] == len(layer_ids-listed)
    for probe in phase["transitive_probes"]:
        assert dependency_probe(env,probe["source"],probe["target"]) == probe
    print("PASS Phase II. Inventar, Quellen, gespeicherte direkte Kanten, Registry-Verweise:",phase["verified_references"])
    print("PASS comparison with Rev10 manifest.",check_original(),"input files checked.")


if __name__ == "__main__":
    main()
