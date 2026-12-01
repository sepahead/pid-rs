prelude
import A1Proof
import A2Proof
import CountProof
import A2Fixtures
import Lean.Elab.Tactic.Guard
open A2 A2.Examples
#guard (read108 ((D1Whole.emit copy) ++ [10])).isSome
