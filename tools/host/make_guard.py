#!/usr/bin/env python3
"""Generate a fail-closed sorry/axiom guard (host tool, outside mathematical sources).
usage: make_guard.py OUT.lean Module1 [Module2 ...]   (module name _local: check the constants of the current file; use --append-to FILE)
The guard imports the given modules (fails closed if an .olean is missing) and rejects any public or private
constant of these modules whose type or value contains `sorryAx` (including synthetic sorries from error recovery
or heartbeat aborts), any axiom outside {propext, Quot.sound}, axiom/opaque declarations, unsafe or
implemented_by declarations. Prints 'HOST GUARD PASS: <n> constants' or throws an error."""
import sys
args=sys.argv[1:]
names=[]
if '--names' in args:
    i=args.index('--names'); names=[l.split('\t')[2] for l in open(args[i+1]).read().splitlines()[1:] if l.strip()] if args[i+1].endswith('.tsv') else open(args[i+1]).read().split(); del args[i:i+2]
append = args[0]=='--append-to'
if append: args=args[1:]
out, mods = args[0], args[1:]
assert mods
local_mode = '_local' in mods
mods=[m for m in mods if m!='_local']
L = ([] if append else ['import Lean'] + [f'import {m}' for m in mods]) + ['', 'open Lean Elab Command in', '',
 'run_cmd do',
 '  let guardModules : List Lean.Name := [' + ', '.join('`'+m for m in mods) + ']',
 '  let localMode : Bool := ' + ('true' if local_mode else 'false'),
 '  let env ← getEnv',
 '  let allowed : List Name := [``propext, ``Quot.sound]',
 '  let mut bad : Array String := #[]',
 '  let mut n : Nat := 0',
 '  let mut seen : List Name := []',
 '  for (c, ci) in env.constants.toList do',
 '    let isLocal := (env.getModuleIdxFor? c).isNone',
 '    let m : Lean.Name := match env.getModuleIdxFor? c with',
 '      | some idx => (env.header.moduleNames[idx.toNat]?).getD Lean.Name.anonymous',
 '      | none => `_local',
 '    if isLocal then',
 '      if !localMode || c.isInternal then continue',
 '    else if !(guardModules.contains m) then continue',
 '    n := n + 1',
 '    if !seen.contains m then seen := m :: seen',
 '    if ci.type.hasSorry then bad := bad.push s!"{c}: sorry in type"',
 '    match ci.value? (allowOpaque := true) with',
 '    | some v => if v.hasSorry then bad := bad.push s!"{c}: sorry in value"',
 '    | none => pure ()',
 '    match ci with',
 '    | .axiomInfo _ => bad := bad.push s!"{c}: axiom declaration"',
 '    | .opaqueInfo _ => bad := bad.push s!"{c}: opaque declaration"',
 '    | _ => pure ()',
 '    if ci.isUnsafe then bad := bad.push s!"{c}: unsafe"',
 '    if (Compiler.implementedByAttr.getParam? env c).isSome then bad := bad.push s!"{c}: implemented_by"',
 '    let axs ← liftCoreM (collectAxioms c)',
 '    for a in axs do',
 '      if !allowed.contains a then bad := bad.push s!"{c}: forbidden axiom {a}"',
 '  for m in guardModules do',
 '    if !seen.contains m then bad := bad.push s!"module without constants: {m}"',
 '  if localMode && !seen.contains `_local then bad := bad.push "no local constants"',
 '  let targetNames : List Lean.Name := [' + ', '.join('`'+x for x in names) + ']',
 '  for c in targetNames do',
 '    match env.find? c with',
 '    | none => bad := bad.push s!"{c}: target constant missing"',
 '    | some ci =>',
 '      if ci.type.hasSorry then bad := bad.push s!"{c}: sorry in type (name lookup)"',
 '      match ci.value? (allowOpaque := true) with',
 '      | some v => if v.hasSorry then bad := bad.push s!"{c}: sorry in value (name lookup)"',
 '      | none => pure ()',
 '      let axs ← liftCoreM (collectAxioms c)',
 '      for a in axs do',
 '        if !allowed.contains a then bad := bad.push s!"{c}: forbidden axiom {a} (name lookup)"',
 '  if bad.isEmpty then Lean.logInfo m!"HOST GUARD PASS: {n} enumerated constants, {targetNames.length} named targets"',
 '  else throwError m!"HOST GUARD FAIL ({bad.size}): {bad.toList.take 20}"', '']
txt='\n'.join(L)
if append:
    base=open(out).read()
    if not base.lstrip().startswith('import Lean'): base='import Lean\n'+base
    txt=base+'\n'+txt
open(out, 'w').write(txt)
