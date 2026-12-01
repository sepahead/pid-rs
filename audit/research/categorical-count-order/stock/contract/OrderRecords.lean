prelude
import OrderProof
import ExpressionDag
import Lean.Elab.Command
import Lean.Util.FoldConsts
import Lean.Util.CollectAxioms
open Lean Elab Command
set_option maxRecDepth 12000
def formalDependencyNames (env : Environment) (start : Name) : CommandElabM (List Name × List Name) := do
  let mut todo := [start]
  let mut seen : NameSet := {}
  let mut assumptions : List Name := []
  while !todo.isEmpty do
    let c := todo.head!
    todo := todo.tail!
    if seen.contains c then continue
    seen := seen.insert c
    let some ci := env.checked.get.find? c | throwError "missing formal dependency {c}"
    if ci.isUnsafe || ci.isPartial then throwError "ineligible formal dependency {c}"
    let mut deps := ci.type.getUsedConstants.toList
    if let some e := ci.value? true then deps := e.getUsedConstants.toList ++ deps
    match ci with
    | .axiomInfo _ => assumptions := c :: assumptions
    | .inductInfo i => deps := i.all ++ i.ctors ++ deps
    | .ctorInfo k => deps := k.induct :: deps
    | .recInfo r =>
      deps := r.all ++ deps
      for rule in r.rules do
        deps := rule.ctor :: (rule.rhs.getUsedConstants.toList ++ deps)
    | _ => pure ()
    todo := deps ++ todo
  return (seen.toList, assumptions)

run_cmd do
  let env := (← getEnv).setExporting false
  let names := [`CountOrder.lookup_node, `CountOrder.source_identities, `CountOrder.row_bits, `CountOrder.three_counts, `CountOrder.pattern_bound, `CountOrder.mask_at, `CountOrder.probe_admission, `CountOrder.combined_admission, `CountOrder.probes_joint, `CountOrder.read_node, `CountOrder.table_mono, `CountOrder.universal_u, `CountOrder.universal_v, `CountOrder.one_table, `CountOrder.opposed_pairs, `CountOrder.two_measurements_impossible]
  let some requested ← IO.getEnv "COUNT_ORDER_DECLARATION" | throwError "the fixed named declaration is required"
  let selected := names.filter (fun n => n.toString == requested)
  unless selected.length == 1 do throwError "unregistered declaration"
  for name in selected do
    let ci ← getConstInfo name
    let some owner := env.getModuleIdxFor? name | throwError "cannot find owner"
    let .thmInfo t := ci | throwError "expected theorem"
    let v := t.value
    for e in [ci.type, v] do
      if e.hasMVar || e.hasFVar || e.hasLevelMVar || e.hasLooseBVars then throwError "open term"
    let (used, assumptions) ← formalDependencyNames env name
    let sortNames := fun (ns : List Name) => (ns.map Name.toString).mergeSort (· ≤ ·)
    let ax := sortNames (← collectAxioms name).toList
    unless ax == sortNames assumptions do throwError "independent kernel dependency scans disagree"
    let .ok representation := ReceiptDag.wire ci.type v | throwError "full exact expression encoding or recovery failed"
    let .ok frame := Json.parse representation | throwError "frame parse failed"
    IO.println (Json.mkObj [("name", toJson name.toString), ("axioms", toJson ax),
      ("closure", toJson (sortNames used)),
      ("owner", toJson env.header.moduleNames[owner.toNat]!.toString),
      ("trust", toJson env.header.trustLevel.toNat), ("frame",frame)]).compress
