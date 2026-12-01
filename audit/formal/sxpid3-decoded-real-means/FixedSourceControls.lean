prelude
import A2Fixtures
import Lean.Elab.Tactic.Guard
open A2
open A2.Examples
#guard D1Whole.readFile (D1Whole.emit A1.Examples.revealing) == some A1.Examples.revealing
#guard D1Whole.readFile (D1Whole.emit A1.Examples.uneven) == some A1.Examples.uneven
#guard D1Whole.readFile (D1Whole.emit A1.Examples.negative) == some A1.Examples.negative
#guard D1Whole.total A1.Examples.revealing == 3
#guard A1.Examples.revealing.length == 2
#guard projected A1.Examples.revealing 37 == some (mkRat 27 4)
#guard projected A1.Examples.revealing 19 == some 1
#guard projected A1.Examples.uneven 37 == some 1
#guard projected A1.Examples.uneven 19 == some (mkRat 27 4)
#guard projected A1.Examples.replicated 1 == some (mkRat 729 16)
#guard projected A1.Examples.negative 100 == some (mkRat 9 16)
#guard projected A2.Examples.copy 70 == some 4
#guard projected A1.Examples.revealing 36 == some 1
#guard (read108 ((D1Whole.emit A1.Examples.revealing) ++ [10])).isNone
