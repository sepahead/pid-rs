prelude
import EventFixtures
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts targetWord 6 zero).map Counts.v == some 2
