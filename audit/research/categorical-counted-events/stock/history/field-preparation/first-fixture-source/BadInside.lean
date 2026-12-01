prelude
import EventFixtures
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts sourceWord 2 zero).map Counts.u == some 2
