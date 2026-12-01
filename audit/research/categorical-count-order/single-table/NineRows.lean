prelude
import EventFixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
open CountedEvent CountedEvent.Fixtures
namespace SingleFileOrderWorkedExample
def sample : D1Whole.Bytes := D1Whole.ascii "{\"definition_revision\":\"makkeh-gutknecht-wibral-2021-empirical-sxpid3-nats-v1\",\"rows\":[{\"count\":\"1\",\"source_states\":[[\"0\"],[\"0\"],[\"0\"]],\"target_state\":[\"a\"]},{\"count\":\"1\",\"source_states\":[[\"0\"],[\"0\"],[\"0\"]],\"target_state\":[\"b\"]},{\"count\":\"1\",\"source_states\":[[\"0\"],[\"0\"],[\"0\"]],\"target_state\":[\"c\"]},{\"count\":\"1\",\"source_states\":[[\"0\"],[\"0\"],[\"1\"]],\"target_state\":[\"a\"]},{\"count\":\"1\",\"source_states\":[[\"0\"],[\"1\"],[\"0\"]],\"target_state\":[\"c\"]},{\"count\":\"1\",\"source_states\":[[\"0\"],[\"1\"],[\"1\"]],\"target_state\":[\"a\"]},{\"count\":\"1\",\"source_states\":[[\"1\"],[\"0\"],[\"0\"]],\"target_state\":[\"b\"]},{\"count\":\"1\",\"source_states\":[[\"1\"],[\"0\"],[\"1\"]],\"target_state\":[\"b\"]},{\"count\":\"1\",\"source_states\":[[\"1\"],[\"1\"],[\"0\"]],\"target_state\":[\"c\"]}],\"schema\":\"pid-rs/categorical-sxpid3-count-table/v1\",\"sources\":3,\"units\":\"nats\"}\n"
#guard onlyCounts sample 0 (key "0" "0" "0" "a") == some ⟨9, 6, 3, 3⟩
#guard onlyCounts sample 0 (key "0" "0" "0" "b") == some ⟨9, 6, 3, 1⟩
#guard onlyCounts sample 0 (key "0" "0" "0" "c") == some ⟨9, 6, 3, 2⟩
#guard onlyCounts sample 1 (key "0" "0" "0" "a") == some ⟨9, 6, 3, 2⟩
#guard onlyCounts sample 1 (key "0" "0" "0" "b") == some ⟨9, 6, 3, 3⟩
#guard onlyCounts sample 1 (key "0" "0" "0" "c") == some ⟨9, 6, 3, 1⟩
#guard onlyCounts sample 2 (key "0" "0" "0" "a") == some ⟨9, 4, 3, 2⟩
#guard onlyCounts sample 2 (key "0" "0" "0" "b") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 2 (key "0" "0" "0" "c") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 3 (key "0" "0" "0" "a") == some ⟨9, 6, 3, 1⟩
#guard onlyCounts sample 3 (key "0" "0" "0" "b") == some ⟨9, 6, 3, 2⟩
#guard onlyCounts sample 3 (key "0" "0" "0" "c") == some ⟨9, 6, 3, 3⟩
#guard onlyCounts sample 4 (key "0" "0" "0" "a") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 4 (key "0" "0" "0" "b") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 4 (key "0" "0" "0" "c") == some ⟨9, 4, 3, 2⟩
#guard onlyCounts sample 5 (key "0" "0" "0" "a") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 5 (key "0" "0" "0" "b") == some ⟨9, 4, 3, 2⟩
#guard onlyCounts sample 5 (key "0" "0" "0" "c") == some ⟨9, 4, 3, 1⟩
#guard onlyCounts sample 6 (key "0" "0" "0" "a") == some ⟨9, 3, 3, 1⟩
#guard onlyCounts sample 6 (key "0" "0" "0" "b") == some ⟨9, 3, 3, 1⟩
#guard onlyCounts sample 6 (key "0" "0" "0" "c") == some ⟨9, 3, 3, 1⟩
#guard onlyCounts sample 7 (key "0" "0" "0" "a") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 7 (key "0" "0" "0" "b") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 7 (key "0" "0" "0" "c") == some ⟨9, 8, 3, 2⟩
#guard onlyCounts sample 8 (key "0" "0" "0" "a") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 8 (key "0" "0" "0" "b") == some ⟨9, 8, 3, 2⟩
#guard onlyCounts sample 8 (key "0" "0" "0" "c") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 9 (key "0" "0" "0" "a") == some ⟨9, 7, 3, 3⟩
#guard onlyCounts sample 9 (key "0" "0" "0" "b") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 9 (key "0" "0" "0" "c") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 10 (key "0" "0" "0" "a") == some ⟨9, 8, 3, 2⟩
#guard onlyCounts sample 10 (key "0" "0" "0" "b") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 10 (key "0" "0" "0" "c") == some ⟨9, 8, 3, 3⟩
#guard onlyCounts sample 11 (key "0" "0" "0" "a") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 11 (key "0" "0" "0" "b") == some ⟨9, 7, 3, 3⟩
#guard onlyCounts sample 11 (key "0" "0" "0" "c") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 12 (key "0" "0" "0" "a") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 12 (key "0" "0" "0" "b") == some ⟨9, 7, 3, 2⟩
#guard onlyCounts sample 12 (key "0" "0" "0" "c") == some ⟨9, 7, 3, 3⟩
#guard onlyCounts sample 13 (key "0" "0" "0" "a") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 13 (key "0" "0" "0" "b") == some ⟨9, 5, 3, 1⟩
#guard onlyCounts sample 13 (key "0" "0" "0" "c") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 14 (key "0" "0" "0" "a") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 14 (key "0" "0" "0" "b") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 14 (key "0" "0" "0" "c") == some ⟨9, 5, 3, 1⟩
#guard onlyCounts sample 15 (key "0" "0" "0" "a") == some ⟨9, 5, 3, 1⟩
#guard onlyCounts sample 15 (key "0" "0" "0" "b") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 15 (key "0" "0" "0" "c") == some ⟨9, 5, 3, 2⟩
#guard onlyCounts sample 16 (key "0" "0" "0" "a") == some ⟨9, 9, 3, 3⟩
#guard onlyCounts sample 16 (key "0" "0" "0" "b") == some ⟨9, 9, 3, 3⟩
#guard onlyCounts sample 16 (key "0" "0" "0" "c") == some ⟨9, 9, 3, 3⟩
#guard onlyCounts sample 17 (key "0" "0" "0" "a") == some ⟨9, 6, 3, 2⟩
#guard onlyCounts sample 17 (key "0" "0" "0" "b") == some ⟨9, 6, 3, 2⟩
#guard onlyCounts sample 17 (key "0" "0" "0" "c") == some ⟨9, 6, 3, 2⟩
end SingleFileOrderWorkedExample
