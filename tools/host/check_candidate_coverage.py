#!/usr/bin/env python3
"""Check every public indexed declaration for affected modules, when an index exists.
No claim that modules without an index have been exhaustively checked by this helper.
"""
import csv, hashlib, re
from pathlib import Path
ROOT=Path(__file__).resolve().parents[2]
def candidate_expectations(modules, names):
    out={}; theorems={}
    for m in modules:
        name=m['m']
        if name not in names:continue
        p=ROOT/m['p']; idx=p.parent/'CANDIDATE_INDEX.tsv'
        if not idx.is_file():
            if name.startswith("Phase3_"):raise ValueError(f"Missing candidate index: {name}")
            continue
        rows=[r for r in csv.DictReader(idx.open(),delimiter='\t') if r['file']==p.name]
        if not rows:raise ValueError(f'No candidate rows for {name}')
        text=p.read_text().splitlines();digest=hashlib.sha256(p.read_bytes()).hexdigest()
        for r in rows:
            if r['sha256']!=digest:raise ValueError(f'Stale source hash: {r["declaration"]}')
            decl=r['declaration'];match=re.match(r'\s*(theorem|def|abbrev|structure|inductive)\s+(\S+)',text[int(r['line'])-1])
            if not match or match[2]!=decl.rsplit('.',1)[-1]:raise ValueError(f'Stale index line: {decl}')
            if decl in out:raise ValueError(f'Duplicate indexed declaration: {decl}')
            out[decl]=name
            if match[1]=='theorem':theorems[decl]=name
    return out,theorems


def source_inventory():
    return [{'m':r['module'],'p':r['source']} for r in csv.DictReader((ROOT/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t')]
