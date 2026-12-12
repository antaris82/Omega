#!/usr/bin/env python3
"""Emit a Lean audit checking every declaration in the chosen compiled roots."""

import argparse
from pathlib import Path

parser = argparse.ArgumentParser(description=__doc__)
parser.add_argument("--root", type=Path, default=Path("."))
parser.add_argument("--smoke", action="store_true")
parser.add_argument("--foil", action="store_true")
parser.add_argument("--foil-only", action="store_true")
args = parser.parse_args()
assert not (args.smoke and (args.foil or args.foil_only))
roots = ("FoilCandidate",) if args.foil_only else ("Kinematics", "Dynamics", "Bridge") + (("FoilCandidate",) if args.foil else ())
modules = {
    ".".join(path.relative_to(args.root).with_suffix("").parts)
    for root in roots for path in (args.root / root).rglob("*.lean")
}
if args.smoke:
    modules = {"Bridge.ScalarChartPort", "Bridge.ExactScalarPorts"}
print("import Lean")
for mod in sorted(modules):
    print(f"import {mod}")
body = r"""
open Lean Elab Command

set_option maxHeartbeats 0 in
run_cmd do
  let env ← getEnv
  let names := env.header.moduleNames
  let mut total : Nat := 0
  let mut bad := #[]
  for (decl, _) in env.constants.toList do
    let some idx := env.getModuleIdxFor? decl | continue
    let some owner := names[idx.toNat]? | continue
    if !((["Kinematics", "Dynamics", "Bridge"] : List String).contains
           owner.getRoot.toString) then continue
    total := total + 1
    let axioms ← Lean.collectAxioms decl
    let rejected := axioms.filter fun a =>
      !(([`propext, `Classical.choice, `Quot.sound] : List Name).contains a)
    if !rejected.isEmpty then
      bad := bad.push (owner, decl, rejected)
  for (owner, decl, axs) in bad do
    logError m!"Unexpected axioms {axs} in {owner}:{decl}"
  if total = 0 then
    throwError "Vendor audit ran on zero declarations"
  if bad.isEmpty then
    logInfo m!"Vendor axiom audit passed: {total} declarations"
"""
import json
print(body.replace('["Kinematics", "Dynamics", "Bridge"]', json.dumps(list(roots))))
