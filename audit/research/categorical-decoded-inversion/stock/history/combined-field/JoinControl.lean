prelude
import A1Proof
import A2Proof
import CountProof
import A2Fixtures
import Lean.Elab.Tactic.Guard
open A2 A2.Examples
#guard projected copy 70 == some 4
#guard projected copy 107 == some 1
#guard projected A1.Examples.negative 100 == some (mkRat 9 16)
#guard (read108 ((D1Whole.emit copy) ++ [10])).isNone
#guard (A1.read54 ((D1Whole.emit copy) ++ [10])).isNone
#guard (zeta 16).count (true,16) == 1
#guard ((true,(16 : Node)) :: zeta 16).count (true,16) == 2
