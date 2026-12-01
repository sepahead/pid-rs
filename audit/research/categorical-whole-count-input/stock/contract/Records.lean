prelude
import WholeProof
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
  let names := [`D1Whole.literal_iff, `D1Whole.before_exact, `D1Whole.after_exact, `D1Whole.seq_exact, `D1Whole.quote_complete, `D1Whole.quote_sound, `D1Whole.quoted_exact, `D1Whole.decimal_char, `D1Whole.decimal_value, `D1Whole.decimal_quote_free, `D1Whole.count_length_bound, `D1Whole.count_exact, `D1Whole.state_exact, `D1Whole.row_exact, `D1Whole.shape_exact, `D1Whole.prefix_iff, `D1Whole.file_iff, `D1Whole.prefix_unique, `D1Whole.prefix_size, `D1Whole.state_min_size, `D1Whole.row_min_size, `D1Whole.file_min_size, `D1Whole.weight_of_member, `D1Whole.member_of_weight, `D1Whole.map_graph, `D1Whole.sorted_map_ext, `D1Whole.map_wire_iff, `D1Whole.two_tables_admitted]
  let some requested ← IO.getEnv "D1_READ_DECLARATION" | throwError "the fixed named declaration is required"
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
