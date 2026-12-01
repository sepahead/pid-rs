prelude
import EventFixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts sourceWord 7 missing).map Counts.v == some 0
