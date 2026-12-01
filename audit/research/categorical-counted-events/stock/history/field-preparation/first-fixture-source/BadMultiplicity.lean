prelude
import EventFixtures
open CountedEvent CountedEvent.Fixtures
#guard (onlyCounts weightedWord 2 zero).map Counts.v == some 1
