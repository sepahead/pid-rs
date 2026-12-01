prelude
import ExpressionDag
import Lean.Elab.Command
open Lean Elab Command ReceiptDag
run_cmd do
  let n := Name.str (.num (.str .anonymous "a.b") 19) "n"
  let u : Level := .imax (.succ .zero) (.max (.param n) .zero)
  let t : Expr := .forallE n (.sort u) (.bvar 0) .strictImplicit
  let md : MData := ⟨[(n, .ofString "x"),(.anonymous,.ofName n)]⟩
  let shared : Expr := .app (.const n [u]) (.lit (.natVal 89))
  let b : Expr := .letE n (.sort .zero) (.lit (.strVal "x")) (.app shared shared) true
  let v : Expr := .lam n t (.mdata md (.proj n 2 b)) .instImplicit
  let .ok s := wire t v | throwError "complete positive graph rejected"
  let .ok j := Json.parse s | throwError "bad received JSON"
  let .ok (rt,rv) := recover j | throwError "bad recovered terms"
  unless Expr.equal rt t && Expr.equal rv v do throwError "restoration"
  unless !(Expr.equal rt (.forallE (.str n "other") (.sort u) (.bvar 0) .strictImplicit)) do throwError "binder name not checked"
  unless !(Expr.equal rt (.forallE n (.sort u) (.bvar 0) .implicit)) do throwError "binder info not checked"
  let future := Json.mkObj [("nodes",.arr #[node "app" #[natural 1,natural 1]]),("typeRoot",natural 0),("proofRoot",natural 0)]
  unless (recover future).isOk == false do throwError "future reference accepted"
  unless (recover (Json.mkObj [("nodes",.arr #[]),("typeRoot",natural 0),("proofRoot",natural 1)])).isOk == false do throwError "missing root accepted"
  unless (pack (.fvar ⟨n⟩) v).isOk == false do throwError "free variable accepted"
  unless (pack (.mvar ⟨n⟩) v).isOk == false do throwError "metavariable accepted"
  unless (pack t (.mdata ⟨[(n,.ofSyntax .missing)]⟩ v)).isOk == false do throwError "untransferred metadata accepted"
  IO.println "PASS exact JSON expression reconstruction, shared child, binder/annotation, levels, metadata and seven adverse controls"
