prelude
import OrderModel
import Lean.Elab.Tactic.Guard
open CountOrder CountedEvent
#guard (observe combined (node 6) (center "1")).v == 3
