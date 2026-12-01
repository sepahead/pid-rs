prelude
import ExpressionDag
import Lean.Elab.Command
open Lean Elab Command ReceiptDag

namespace BodyWitness
theorem direct : True := True.intro
theorem indirect : True := direct
end BodyWitness

run_cmd do
  let .thmInfo a ← getConstInfo `BodyWitness.direct | throwError "first theorem missing"
  let .thmInfo b ← getConstInfo `BodyWitness.indirect | throwError "second theorem missing"
  unless Expr.equal a.type b.type do throwError "expected same declared type"
  unless !(Expr.equal a.value b.value) do throwError "body control is equal"
  let .ok real := wire a.type a.value | throwError "true acquisition refused"
  let .ok alteration := wire a.type b.value | throwError "alternate well-typed acquisition failed"
  let .ok j ← pure (Json.parse alteration) | throwError "bad altered JSON"
  let .ok (ct,cp) ← pure (recover j) | throwError "bad altered payload"
  unless Expr.equal ct a.type && !(Expr.equal cp a.value) do throwError "type-only alternative accepted"
  unless real != alteration do throwError "alternate proof has same canonical bytes"
  IO.println "PASS two stock proofs of exactly True, equal declared types, different closed bodies, altered full proof refused"
