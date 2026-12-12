#!/usr/bin/env python3
"""Generate current-environment Lean theorem-type exporter; imports all productive modules."""
import csv,sys,pathlib
root=pathlib.Path(__file__).resolve().parents[2]
out=pathlib.Path(sys.argv[1]).resolve();out.mkdir(parents=True,exist_ok=True)
rows=list(csv.DictReader((root/'tools/export/PROJECT_MODULES.tsv').open(),delimiter='\t'))
# Same import order as ExportDeps_All, not the alphabetical inventory order.
# Different orders can realize generated congruence helpers in different modules.
canonical_imports=[line for line in (root/'tools/export/ExportDeps_All.lean').read_text().splitlines() if line.startswith('import ')]
assert canonical_imports and canonical_imports[0]=='import Lean'
assert len(canonical_imports)==len(set(canonical_imports))
assert all(line.removeprefix('import ') in {r['module'] for r in rows} for line in canonical_imports[1:])
imports='\n'.join(canonical_imports)
code=r'''@IMPORTS@
open Lean Meta
def isGeneratedMatchName (n : Name) : Bool :=
  match n with
  | .str _ s =>
    let rest := s.toList.drop 6
    s.startsWith "match_" && !rest.isEmpty && rest.all (fun c => c.isDigit || c == '_') && rest.head!.isDigit
  | _ => false

def isGeneratedEqName (n : Name) : Bool :=
  let segments := n.toString.splitOn ".eq_"
  if segments.length <= 1 then false
  else
    let suffix := segments.getLast!
    suffix == "def" || (suffix.toNat?).isSome
#eval show MetaM Unit from do
  let env ← getEnv
  let names := env.header.moduleNames
  let modsText ← IO.FS.readFile "@MODULES@"
  let modSet : Std.HashSet Name := modsText.splitOn "\n" |>.foldl (fun s m => if m.isEmpty then s else s.insert m.toName) {}
  let h ← IO.FS.Handle.mk "@OUTPUT@" .write
  let hID ← IO.FS.Handle.mk "@IDENTITY@" .write
  for (n, ci) in env.constants.map₁.toList do
    let some idx := env.getModuleIdxFor? n | continue
    let m := names[idx.toNat]!
    unless modSet.contains m do continue
    if n.isInternal || (n.toString.splitOn "._").length > 1 || isGeneratedMatchName n || (n.toString.splitOn ".proof_").length > 1 || isGeneratedEqName n then continue
    if let .thmInfo tv := ci then
      hID.putStrLn s!"{n}\t{m}\t{hash ci.type}\t{hash tv.value}"
      let typ := ((toString (← ppExpr ci.type)).replace "\t" " ").replace "\n" " "
      h.putStrLn s!"{n}\t{m}\t{typ}"
'''
code=code.replace('@IMPORTS@',imports).replace('@MODULES@',str(out/'mods.txt')).replace('@OUTPUT@',str(out/'theorem_types.tsv')).replace('@IDENTITY@',str(out/'theorem_identity.tsv'))
(out/'mods.txt').write_text('\n'.join(x['module'] for x in rows))
(out/'FullTypes.lean').write_text(code)
print('generated',len(rows),'imports, host-only output',out)
