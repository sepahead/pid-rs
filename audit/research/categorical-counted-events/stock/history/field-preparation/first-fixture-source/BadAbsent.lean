prelude
import EventFixtures
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts sourceWord 7 missing).map Counts.v == some 0
