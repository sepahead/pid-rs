prelude
import EventFixtures
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts sourceWord 7 zero).map Counts.u == some 1
