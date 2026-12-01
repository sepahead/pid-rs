prelude
import OrderModel
import Lean.Elab.Tactic.Guard
open CountOrder CountedEvent
#guard D1Whole.readFile [] == some (probeRows 0)
