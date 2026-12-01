prelude
import WholeProof
import Fixtures
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
open D1Whole D1Whole.Fixtures
#check D1Whole.literal_iff
#print axioms D1Whole.literal_iff
#check D1Whole.before_exact
#print axioms D1Whole.before_exact
#check D1Whole.after_exact
#print axioms D1Whole.after_exact
#check D1Whole.seq_exact
#print axioms D1Whole.seq_exact
#check D1Whole.quote_complete
#print axioms D1Whole.quote_complete
#check D1Whole.quote_sound
#print axioms D1Whole.quote_sound
#check D1Whole.quoted_exact
#print axioms D1Whole.quoted_exact
#check D1Whole.decimal_char
#print axioms D1Whole.decimal_char
#check D1Whole.decimal_value
#print axioms D1Whole.decimal_value
#check D1Whole.decimal_quote_free
#print axioms D1Whole.decimal_quote_free
#check D1Whole.count_length_bound
#print axioms D1Whole.count_length_bound
#check D1Whole.count_exact
#print axioms D1Whole.count_exact
#check D1Whole.state_exact
#print axioms D1Whole.state_exact
#check D1Whole.row_exact
#print axioms D1Whole.row_exact
#check D1Whole.shape_exact
#print axioms D1Whole.shape_exact
#check D1Whole.prefix_iff
#print axioms D1Whole.prefix_iff
#check D1Whole.file_iff
#print axioms D1Whole.file_iff
#check D1Whole.prefix_unique
#print axioms D1Whole.prefix_unique
#check D1Whole.prefix_size
#print axioms D1Whole.prefix_size
#check D1Whole.state_min_size
#print axioms D1Whole.state_min_size
#check D1Whole.row_min_size
#print axioms D1Whole.row_min_size
#check D1Whole.file_min_size
#print axioms D1Whole.file_min_size
#check D1Whole.weight_of_member
#print axioms D1Whole.weight_of_member
#check D1Whole.member_of_weight
#print axioms D1Whole.member_of_weight
#check D1Whole.map_graph
#print axioms D1Whole.map_graph
#check D1Whole.sorted_map_ext
#print axioms D1Whole.sorted_map_ext
#check D1Whole.map_wire_iff
#print axioms D1Whole.map_wire_iff
#check D1Whole.two_tables_admitted
#print axioms D1Whole.two_tables_admitted
#guard (readFile unitInput == some unitRows)
#guard (readFile prefixInput == some prefixRows)
#guard (readPrefix (unitInput ++ [44, 255, 0]) == some (unitRows, [44, 255, 0]))
#guard (readPrefix (unitInput ++ unitInput) == some (unitRows, unitInput))
#guard (readFile (unitInput ++ [44]) == none)
#guard (readFile emptySupport == none)
#guard (readFile zeroLeadingInput == none)
#guard (readFile reorderedInput == none)
#guard (readFile nineInput == some nineRows)
#guard ((emit unitRows).length == 239)
#guard decide (unitInput ≠ nineInput)
#guard decide ((keyStates (prefixRows[0]!).2 < keyStates (prefixRows[1]!).2))
