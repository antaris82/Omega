#!/usr/bin/env python3
"""Generate Lean export files for the thread map and classification tools.

Usage: python3 gen_lean.py <project_root> <output_directory>
Generated .lean files reside ONLY in the output directory (not in the project),
leaving the Lake inventory and integrity manifest unchanged.
"""
import sys, csv, os
from pathlib import Path
root = Path(sys.argv[1]).resolve(); out = Path(sys.argv[2]).resolve(); out.mkdir(parents=True, exist_ok=True)
rows = list(csv.DictReader(open(root / 'tools/export/PROJECT_MODULES.tsv', encoding='utf-8'), delimiter='\t'))
missing = [r['module'] for r in rows if not (root / '.lake/build/lib/lean' / (r['module'].replace('.', '/') + '.olean')).exists()]
if missing:
    raise SystemExit(f'FAIL CLOSED: {len(missing)} project OLEAN files missing; examples: {missing[:12]}')
mods = [r['module'] for r in rows]
# Optional scoped export. Keep the full canonical import environment, but
# restrict expensive declaration and binder processing to the requested modules.
selected = mods
if len(sys.argv) > 3:
    selected = Path(sys.argv[3]).read_text().splitlines()
    if not selected or len(selected) != len(set(selected)) or not set(selected) <= set(mods):
        raise SystemExit('FAIL CLOSED: invalid scoped module list')
(out / 'mods.txt').write_text('\n'.join(selected), encoding='utf-8')
# The raw Environment Export and all projected export views MUST import modules in
# the identical order. The on-demand Lean realization of .congr_simp changes its
# owning module when the import order differs (confirmed in the Rev12 review).
raw_exporter = root / 'tools/export/ExportDeps_All.lean'
canonical_imports = [line for line in raw_exporter.read_text().splitlines() if line.startswith('import ')]
assert canonical_imports.count('import Lean') == 1
assert len(canonical_imports) == len(set(canonical_imports))
assert all(line == 'import Lean' or line.removeprefix('import ') in set(mods) for line in canonical_imports), 'Raw exporter has foreign project import'
hdr = '\n'.join(canonical_imports) + '\n'

BODIES = {'DepGraph': 'open Lean Meta\n\ndef isGeneratedMatchName (n : Name) : Bool :=\n  match n with\n  | .str _ s =>\n    let rest := s.toList.drop 6\n    s.startsWith "match_" && !rest.isEmpty && rest.all (fun c => c.isDigit || c == \'_\') && rest.head!.isDigit\n  | _ => false\n\ndef isGeneratedEqName (n : Name) : Bool :=\n  let segments := n.toString.splitOn ".eq_"\n  if segments.length <= 1 then false\n  else\n    let suffix := segments.getLast!\n    suffix == "def" || (suffix.toNat?).isSome\n\ndef isAux (n : Name) : Bool :=\n  n.isInternal || (n.toString.splitOn "._").length > 1 || isGeneratedMatchName n || (n.toString.splitOn ".proof_").length > 1 || isGeneratedEqName n\n\ndef clean (s : String) : String := (s.replace "\\t" " ").replace "\\n" " "\n\n/-- Constants of an expression; auxiliary constants are expanded transitively. -/\npartial def refsOf (env : Environment) (e : Expr) (seen : IO.Ref (Std.HashSet Name)) (acc : IO.Ref (Std.HashSet Name)) : IO Unit := do\n  for c in e.getUsedConstants do\n    if isAux c then\n      if (← seen.get).contains c then continue\n      seen.modify (·.insert c)\n      if let some ci := env.find? c then\n        refsOf env ci.type seen acc\n        match ci with\n        | .thmInfo tv => refsOf env tv.value seen acc\n        | .defnInfo dv => refsOf env dv.value seen acc\n        | _ => pure ()\n    else acc.modify (·.insert c)\n\n#eval show MetaM Unit from do\n  let env ← getEnv\n  let modsTxt ← IO.FS.readFile "@MODS@"\n  let modSet : Std.HashSet Name := modsTxt.splitOn "\\n" |>.foldl (fun s m => if m.isEmpty then s else s.insert m.toName) {}\n  let names := env.header.moduleNames\n  let h ← IO.FS.Handle.mk "@OUT@/graph.tsv" .write\n  let hID ← IO.FS.Handle.mk "@OUT@/declaration_identity.tsv" .write\n  let mut nN := 0\n  for (n, ci) in env.constants.map₁.toList do\n    let some idx := env.getModuleIdxFor? n | continue\n    let modName := names[idx.toNat]!\n    unless modSet.contains modName do continue\n    if isAux n then continue\n    let kind := match ci with\n      | .defnInfo _ => "def" | .thmInfo _ => "thm" | .axiomInfo _ => "axiom"\n      | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "ind"\n      | .ctorInfo _ => "ctor" | .recInfo _ => "rec"\n    let propStmt ← try isProp ci.type catch _ => pure false\n    h.putStrLn s!"N\\t{n}\\t{modName}\\t{kind}\\t{if propStmt then 1 else 0}"\n    nN := nN + 1\n    let seenT ← IO.mkRef ({} : Std.HashSet Name)\n    let accT ← IO.mkRef ({} : Std.HashSet Name)\n    refsOf env ci.type seenT accT\n    for c in (← accT.get).toList do\n      if c != n then h.putStrLn s!"T\\t{n}\\t{c}"\n    let vOpt : Option Expr := match ci with\n      | .thmInfo tv => some tv.value\n      | .defnInfo dv => some dv.value\n      | _ => none\n    let vh : UInt64 := (vOpt.map hash).getD 0\n    hID.putStrLn s!"{n}\\t{kind}\\t{modName}\\t{hash ci.type}\\t{vh}"\n    if let some v := vOpt then\n      let seenV ← IO.mkRef ({} : Std.HashSet Name)\n      let accV ← IO.mkRef ({} : Std.HashSet Name)\n      refsOf env v seenV accV\n      for c in (← accV.get).toList do\n        if c != n then h.putStrLn s!"V\\t{n}\\t{c}"\n  -- external constants with module\n  IO.println s!"Nodes {nN}"\n', 'Klass': 'open Lean Meta\n\ndef isGeneratedMatchName (n : Name) : Bool :=\n  match n with\n  | .str _ s =>\n    let rest := s.toList.drop 6\n    s.startsWith "match_" && !rest.isEmpty && rest.all (fun c => c.isDigit || c == \'_\') && rest.head!.isDigit\n  | _ => false\n\npartial def headOf (e : Expr) : MetaM String := do\n  let e ← instantiateMVars e\n  if e.isForall then\n    forallTelescope e fun _ b => do\n      let h ← headOf b\n      return "∀→" ++ h\n  else\n    match e.getAppFn with\n    | .const n _ => return n.toString\n    | .sort _ => return "Sort"\n    | .fvar _ => return "?"\n    | _ => return "?"\n\ndef isInternal (n : Name) : Bool :=\n  n.isInternal || (n.toString.splitOn "._").length > 1 || (n.toString.splitOn ".proof_").length > 1 || isGeneratedMatchName n\n\ndef clean (s : String) : String := (s.replace "\\t" " ").replace "\\n" " "\n\n#eval show MetaM Unit from do\n  let env ← getEnv\n  let modsTxt ← IO.FS.readFile "@MODS@"\n  let modSet : Std.HashSet Name := modsTxt.splitOn "\\n" |>.foldl (fun s m => if m.isEmpty then s else s.insert m.toName) {}\n  let names := env.header.moduleNames\n  let mut out : Array String := #[]\n  let mut defHeads : Array String := #[]\n  let mut nT := 0\n  let hID ← IO.FS.Handle.mk "@OUT@/binder_identity.tsv" .write\n  for (n, ci) in env.constants.map₁.toList do\n    let some idx := env.getModuleIdxFor? n | continue\n    let modName := names[idx.toNat]!\n    unless modSet.contains modName do continue\n    if isInternal n then continue\n    match ci with\n    | .thmInfo tv =>\n      hID.putStrLn s!"{n}\\t{modName}\\t{hash ci.type}\\t{hash tv.value}"\n      nT := nT + 1\n      try\n        let lines ← forallTelescope ci.type fun xs _ => do\n          let mut acc : Array String := #[]\n          for i in [0:xs.size] do\n            let x := xs[i]!\n            let t ← inferType x\n            let p ← isProp t\n            let h ← headOf t\n            let dep := (xs.extract 0 i).any (fun y => t.containsFVar y.fvarId!)\n            let mut depTerm := false\n            for j in [0:i] do\n              let y := xs[j]!\n              if t.containsFVar y.fvarId! then\n                let ty ← inferType y\n                let ybi := (← y.fvarId!.getDecl).binderInfo\n                if !ty.isSort && !ybi.isInstImplicit && !(← isProp ty) then depTerm := true\n            let bi := (← x.fvarId!.getDecl).binderInfo\n            let isInst := bi.isInstImplicit\n            let tStr := clean (toString (← ppExpr t))\n            let tStr := if tStr.length > 160 then String.ofList (tStr.toList.take 160) ++ "…" else tStr\n            acc := acc.push s!"B\\t{n}\\t{modName}\\t{i}\\t{if p then "prop" else "data"}\\t{h}\\t{if dep then 1 else 0}\\t{if isInst then 1 else 0}\\t{if depTerm then 1 else 0}\\t{tStr}"\n          return acc\n        out := out ++ lines\n      catch _ => pure ()\n    | .defnInfo _ | .opaqueInfo _ =>\n      try\n        let h ← forallTelescope ci.type fun _ b => headOf b\n        defHeads := defHeads.push s!"D\\t{n}\\t{modName}\\t{h}"\n      catch _ => pure ()\n    | _ => pure ()\n  IO.FS.writeFile "@OUT@/binders.tsv" ("\\n".intercalate out.toList)\n  IO.FS.writeFile "@OUT@/defheads.tsv" ("\\n".intercalate defHeads.toList)\n  IO.println s!"theorems {nT} binders {out.size} defs {defHeads.size}"\n', 'Heads': 'open Lean Meta\n\ndef clean (s : String) : String := (s.replace "\\t" " ").replace "\\n" " "\n\n#eval show MetaM Unit from do\n  let env ← getEnv\n  let txt ← IO.FS.readFile "@HEADNAMES@"\n  let mut out : Array String := #[]\n  for s in txt.splitOn "\\n" do\n    if s.isEmpty then continue\n    let n := s.toName\n    match env.find? n with\n    | none => out := out.push s!"H\\t{s}\\tunbekannt\\t\\t\\t\\t\\t\\t"\n    | some ci =>\n      let kind := match ci with\n        | .defnInfo _ => "def" | .thmInfo _ => "thm" | .axiomInfo _ => "axiom"\n        | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "inductive"\n        | .ctorInfo _ => "ctor" | .recInfo _ => "rec"\n      let isStruct := isStructure env n\n      let isCls := isClass env n\n      let ctorsInfo ← match ci with\n        | .inductInfo iv => pure s!"{iv.ctors.length}"\n        | _ => pure ""\n      let r ← forallTelescope ci.type fun xs b => do\n        let mut ty := 0; let mut inst := 0; let mut term := 0; let mut prf := 0\n        for x in xs do\n          let t ← inferType x\n          let bi := (← x.fvarId!.getDecl).binderInfo\n          if bi.isInstImplicit then inst := inst + 1\n          else if t.isSort then ty := ty + 1\n          else if (← isProp t) then prf := prf + 1\n          else term := term + 1\n        let res := toString (← ppExpr b)\n        return s!"{ty}\\t{inst}\\t{term}\\t{prf}\\t{clean res}"\n      let shape ← match ci with\n        | .defnInfo dv => lambdaTelescope dv.value fun _ body => do\n            forallTelescope body fun ys b => do\n              let mut hd := false; let mut hf := false\n              for y in ys do\n                let t ← inferType y\n                if !t.isSort && !(← isProp t) then\n                  hd := true\n                  if t.isForall then hf := true\n              let hx := (b.find? (fun e => e.isAppOf ``Exists)).isSome\n              let bh := match body.getAppFn with\n                | .const c _ => c.toString\n                | _ => ""\n              return s!"{hd}\\t{hf}\\t{hx}\\t{bh}"\n        | _ => pure "\\t\\t\\t"\n      out := out.push s!"H\\t{s}\\t{kind}\\t{isStruct}\\t{isCls}\\t{ctorsInfo}\\t{r}\\t{shape}"\n  IO.FS.writeFile "@OUT@/heads.tsv" ("\\n".intercalate out.toList)\n  IO.println s!"heads {out.size}"\n', 'Discharge': 'open Lean Meta\n\ndef isInternal (n : Name) : Bool :=\n  n.isInternal || (n.toString.splitOn "._").length > 1\n\n#eval show MetaM Unit from do\n  let env ← getEnv\n  let modsTxt ← IO.FS.readFile "@MODS@"\n  let modSet : Std.HashSet Name := modsTxt.splitOn "\\n" |>.foldl (fun s m => if m.isEmpty then s else s.insert m.toName) {}\n  let names := env.header.moduleNames\n  -- all project theorems by head of statement\n  let mut thms : Array (Name × Expr) := #[]\n  for (n, ci) in env.constants.map₁.toList do\n    let some idx := env.getModuleIdxFor? n | continue\n    unless modSet.contains names[idx.toNat]! do continue\n    if isInternal n then continue\n    if let .thmInfo _ := ci then thms := thms.push (n, ci.type)\n  let mut out : Array String := #[]\n  for (n, ty) in thms do\n    let closed ← forallTelescope ty fun xs _ => do\n      let mut acc : Array (Nat × Expr) := #[]\n      for i in [0:xs.size] do\n        let t ← inferType xs[i]!\n        if (← isProp t) && !((xs.extract 0 i).any (fun y => t.containsFVar y.fvarId!)) && !t.hasFVar then\n          acc := acc.push (i, t)\n      return acc\n    for (i, t) in closed do\n      let mut found : Array Name := #[]\n      for (m, ty2) in thms do\n        if m == n then continue\n        if ty2.getAppFn.constName? != t.getAppFn.constName? && !(t.isForall && ty2.isForall) then continue\n        try\n          if (← withReducible (isDefEq ty2 t)) then found := found.push m\n        catch _ => pure ()\n        if found.size ≥ 3 then break\n      if found.size > 0 then\n        out := out.push s!"{n}\\t{i}\\t{", ".intercalate (found.toList.map toString)}"\n  IO.FS.writeFile "@OUT@/discharge.tsv" ("\\n".intercalate out.toList)\n  IO.println s!"closed binders with an existing proof: {out.size}"\n'}
BODIES['DeclMeta'] = r'''open Lean Meta

-- R79 (Claude): source range, docstring and statement text for each project declaration,
-- so later documentation can be generated without guessing source text.
def isGeneratedMatchName (n : Name) : Bool :=
  match n with
  | .str _ s =>
    let rest := s.toList.drop 6
    s.startsWith "match_" && !rest.isEmpty && rest.all (fun c => c.isDigit || c == '_') && rest.head!.isDigit
  | _ => false

def isAux (n : Name) : Bool :=
  n.isInternal || (n.toString.splitOn "._").length > 1 || isGeneratedMatchName n || (n.toString.splitOn ".proof_").length > 1

def clean (s : String) : String := ((s.replace "\t" " ").replace "\n" "\\n").replace "\r" " "

#eval show MetaM Unit from do
  let env ← getEnv
  let modsTxt ← IO.FS.readFile "@MODS@"
  let modSet : Std.HashSet Name := modsTxt.splitOn "\n" |>.foldl (fun s m => if m.isEmpty then s else s.insert m.toName) {}
  let names := env.header.moduleNames
  let h ← IO.FS.Handle.mk "@OUT@/decl_meta.tsv" .write
  h.putStrLn "declaration\tmodule\tkind\tstart_line\tstart_col\tend_line\tend_col\thas_docstring\tdocstring\tstatement"
  let mut nN := 0; let mut nR := 0; let mut nD := 0
  for (n, ci) in env.constants.map₁.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let modName := names[idx.toNat]!
    unless modSet.contains modName do continue
    if isAux n then continue
    nN := nN + 1
    let kind := match ci with
      | .defnInfo _ => "def" | .thmInfo _ => "thm" | .axiomInfo _ => "axiom"
      | .opaqueInfo _ => "opaque" | .quotInfo _ => "quot" | .inductInfo _ => "ind"
      | .ctorInfo _ => "ctor" | .recInfo _ => "rec"
    let r? ← findDeclarationRanges? n
    let doc? ← findDocString? env n
    let (sl, sc, el, ec) := match r? with
      | some r => (toString r.range.pos.line, toString r.range.pos.column, toString r.range.endPos.line, toString r.range.endPos.column)
      | none => ("", "", "", "")
    if r?.isSome then nR := nR + 1
    let (hd, d) := match doc? with
      | some d => ("1", clean d)
      | none => ("0", "")
    if doc?.isSome then nD := nD + 1
    let st ← try (do let f ← ppExpr ci.type; pure (clean (toString f))) catch _ => pure "?"
    h.putStrLn s!"{n}\t{modName}\t{kind}\t{sl}\t{sc}\t{el}\t{ec}\t{hd}\t{d}\t{st}"
  IO.println s!"Declarations {nN}; with source range {nR}; with docstring {nD}"
'''
for name, b in BODIES.items():
    b = b.replace('@MODS@', str(out / 'mods.txt')).replace('@HEADNAMES@', str(out / 'headnames.txt')).replace('@OUT@', str(out))
    (out / f'{name}.lean').write_text(hdr + b, encoding='utf-8')
print(f'{len(selected)} selected modules / {len(mods)} canonically imported project modules; Lean files in {out}')
