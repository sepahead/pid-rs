prelude
import A1Proof
import A2Proof
import CountProof
import A2Fixtures
import Lean.Elab.Tactic.Guard
open A2 A2.Examples
#guard ((true,(16 : Node)) :: zeta 16).count (true,16) == 1
