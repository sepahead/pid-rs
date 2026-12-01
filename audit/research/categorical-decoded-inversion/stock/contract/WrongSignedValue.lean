prelude
import A1Proof
import A2Proof
import CountProof
import A2Fixtures
import Lean.Elab.Tactic.Guard
open A2 A2.Examples
#guard projected A1.Examples.negative 100 == some (mkRat 16 9)
