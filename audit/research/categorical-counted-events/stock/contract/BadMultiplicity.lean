prelude
import EventFixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts weightedWord 2 zero).map Counts.v == some 1
