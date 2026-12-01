prelude
import A2Fixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 16000
set_option maxHeartbeats 9000000
open A2 A2.Examples
#guard values copy == some [4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 1]
#guard values A1.Examples.negative == some [1, (mkRat 27 4), (mkRat 27 4), (mkRat 27 4), (mkRat 27 4), 27, 27, 1, 1, 1, (mkRat 9 4), (mkRat 9 4), (mkRat 9 4), (mkRat 9 4), (mkRat 27 4), (mkRat 27 4), 1, (mkRat 9 4), 1, 4, 4, 4, 4, 4, 4, 1, 1, 1, 4, 4, 4, 4, 4, 4, 1, 4, 1, (mkRat 27 16), (mkRat 27 16), (mkRat 27 16), (mkRat 27 16), (mkRat 27 4), (mkRat 27 4), 1, 1, 1, (mkRat 9 16), (mkRat 9 16), (mkRat 9 16), (mkRat 9 16), (mkRat 27 16), (mkRat 27 16), 1, (mkRat 9 16), 1, 3, 1, 3, 1, (mkRat 4 3), 1, 1, 1, 1, (mkRat 9 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 4, 1, 1, 1, 1, 1, 1, 1, 1, 3, 1, 3, 1, (mkRat 4 3), 1, 1, 1, 1, (mkRat 9 16), 1, 1, 1, 1, 1, 1, 1]
#guard values A1.Examples.revealing == some [1, (mkRat 27 4), (mkRat 27 4), 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
#guard values A1.Examples.uneven == some [1, (mkRat 27 4), (mkRat 27 4), 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, (mkRat 27 4), (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, (mkRat 27 4), 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1, 1]
#guard (read108 []).isNone
#guard (read108 ((D1Whole.emit copy) ++ [10])).isNone
#guard (projected copy 108).isNone
#guard (true,16) ∈ zeta 6
#guard (true,6) ∉ zeta 16
#guard (false,9) ∈ mobius 0
#guard (false,16) ∈ mobius 17
#guard eval (normal [(true,0),(false,0)]) (zeroAt 0) = 1
#guard eval [(true,0),(false,0)] (zeroAt 0) = 0
