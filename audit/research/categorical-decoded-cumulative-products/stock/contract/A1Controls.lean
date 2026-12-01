prelude
import A1Fixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 16000
set_option maxHeartbeats 2000000
open A1 A1.Examples
#guard D1Whole.readFile (D1Whole.emit uneven) == some uneven
#guard D1Whole.readFile (D1Whole.emit revealing) == some revealing
#guard D1Whole.readFile (D1Whole.emit negative) == some negative
#guard (read54 []).isNone
#guard (read54 ((D1Whole.emit uneven) ++ [10])).isNone
#guard (measured uneven .informative 18).isNone
#guard measured uneven .informative 2 == some (27,4)
#guard measured uneven .misinformative 2 == some (27,4)
#guard measured uneven .net 2 == some (108,108)
#guard measured revealing .informative 2 == some (27,4)
#guard measured revealing .misinformative 2 == some (4,4)
#guard ratioIs (measured revealing .net 2) 27 4
#guard ratioIs (measured replicated .informative 2) 729 16
#guard ratioIs (measured negative .informative 10) 9 4
#guard ratioIs (measured negative .misinformative 10) 4 1
#guard ratioIs (measured negative .net 10) 9 16
#guard ratioIs (measured degenerate .informative 17) 1 1
#guard ratioIs (measured degenerate .misinformative 17) 1 1
#guard ratioIs (measured degenerate .net 17) 1 1
#guard (read54 (D1Whole.emit negative)).map List.length == some 54
#guard serialAt uneven 2 == some (.informative,[.s12],(27,4))
#guard serialAt uneven 20 == some (.misinformative,[.s12],(27,4))
#guard serialAt uneven 38 == some (.net,[.s12],(108,108))
#guard (serialAt uneven 54).isNone
