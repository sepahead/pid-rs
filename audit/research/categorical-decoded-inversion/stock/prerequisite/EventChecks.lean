prelude
import EventProof
import EventFixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
open CountedEvent CountedEvent.Fixtures

#guard registry.map (List.map code) ==
  [[1],[2],[3],[4],[5],[6],[7],[1,2],[1,4],[1,6],[2,4],[2,5],[3,4],[3,5],[3,6],[5,6],[1,2,4],[3,5,6]]
#guard allMasks.map code == [1,2,3,4,5,6,7]
#guard (List.range 8).all fun n => pattern zero (agreement n) == n
#guard (List.range 8).all fun n => allMasks.all fun m =>
  matchMask m zero (agreement n) == (columns m).all (fun a => coordinate zero a == coordinate (agreement n) a)
#guard onlyCounts sourceWord 7 zero == some ⟨2,2,2,2⟩
#guard onlyCounts sourceWord 2 zero == some ⟨2,1,2,1⟩
#guard onlyCounts targetWord 6 zero == some ⟨2,2,1,1⟩
#guard onlyCounts weightedWord 7 zero == some ⟨14,14,9,9⟩
#guard onlyCounts weightedWord 2 zero == some ⟨14,7,9,2⟩
#guard onlyCounts weightedWord 6 changeT == some ⟨14,7,5,5⟩
#guard onlyCounts sourceWord 7 missing == some ⟨2,2,2,2⟩
#guard D1Whole.weight sourceTable missing == 0
#guard onlyCounts sourceWord 7 noTarget == some ⟨2,2,0,0⟩
#guard onlyCounts D1Whole.Fixtures.nineInput 0 (key "A" "B" "C" "T") == some ⟨9,9,9,9⟩
#guard onlyCounts D1Whole.Fixtures.unitInput 17 (key "A" "B" "C" "T") == some ⟨1,1,1,1⟩
#guard onlyCounts D1Whole.Fixtures.prefixInput 0 (key "A" "B" "C" "T") == some ⟨20,1,20,1⟩
#guard (readCounts D1Whole.Fixtures.emptySupport 0 zero).isNone
#guard (readCounts [] 0 zero).isNone
#guard (readCounts sourceWord 18 zero).isNone
#guard (readCounts sourceWord 900 zero).isNone
#guard observe weighted [.s1,.s1,.s2] zero == observe weighted [.s1,.s2] zero
#guard observe weighted [] zero == ⟨14,0,9,0⟩
