prelude
import Complete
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
  let names := [`PIDRealTail.sharp, `CountEnclosure.first_omitted, `CountEnclosure.scheduled_power, `CountEnclosure.scaled_tail, `CountEnclosure.partial_value, `CountEnclosure.inner, `CountEnclosure.peak, `CountEnclosure.shift, `CountEnclosure.reduced, `CountEnclosure.mantissa, `CountEnclosure.signed_sum, `CountEnclosure.raw_correct, `CountEnclosure.round_out, `CountEnclosure.contained, `CountEnclosure.power_gap, `CountEnclosure.inner_width, `OrderOnly.limits, `OrderOnly.lower, `OrderOnly.positive, `OrderOnly.unique, `OrderOnly.mask_product, `OrderOnly.seven, `OrderOnly.log_solve, `CountEnclosure.independent_formula, `CountEnclosure.two_means, `CountEnclosure.all_coordinates, `CountEnclosure.event_bound, `CountEnclosure.point_bound, `CountEnclosure.magnitude, `CountEnclosure.exp_bound, `CountEnclosure.raw_gap, `CountEnclosure.grid_width, `CountEnclosure.decoded_width, `CountEnclosure.scaled_bounds, `CountEnclosure.padded, `CountEnclosure.decoded_padding, `CountEnclosure.signs, `CountEnclosure.report_sound, `CountEnclosure.example_report, `CountEnclosure.bad_input, `CountEnclosure.wrong_product]
  let some requested ← IO.getEnv "A2_DECLARATION" | throwError "the fixed named declaration is required"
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
