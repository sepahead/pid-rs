prelude
import OrderModel
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
open CountOrder CountedEvent
#guard Literals.expectedZeta 2 0
#guard !(Literals.expectedZeta 0 2)
#guard !(Literals.expectedZeta 0 1) && !(Literals.expectedZeta 1 0)
#guard (node 0).map code == [1]
#guard (node 1).map code == [2]
#guard (node 2).map code == [3]
#guard (node 3).map code == [4]
#guard (node 6).map code == [7]
#guard (node 16).map code == [1,2,4]
#guard (node 17).map code == [3,5,6]
#guard D1Whole.readFile (D1Whole.emit (probeRows 0)) == some (probeRows 0)
#guard D1Whole.readFile (D1Whole.emit combined) == some combined
#guard D1Whole.weight combined (center "1") == 1 && D1Whole.weight combined (center "2") == 1 && D1Whole.weight combined (center "3") == 1
#guard D1Whole.weight combined (center "missing") == 0
#guard D1Whole.readFile [] == none
#guard (readCounts (D1Whole.emit combined) 18 (center "1")).isNone
#guard (observe combined (node 6) (center "1")).u == 3
#guard (observe combined (node 6) (center "1")).v == 1
#guard (observe (probeRows 1) (node 16) (center "0")).v == 3
#guard (observe (probeRows 1) (node 6) (center "0")).v == 1
