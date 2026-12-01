prelude
import OrderModel
import Lean.Elab.Tactic.Guard
open CountOrder CountedEvent
#guard (node 0).map code == [2]
