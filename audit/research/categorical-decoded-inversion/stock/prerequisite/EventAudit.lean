prelude
import EventProof
import Lean.Elab.Tactic.Guard
set_option maxRecDepth 12000
set_option maxHeartbeats 6000000
#check @CountedEvent.mask_reflects
#print axioms CountedEvent.mask_reflects
#check @CountedEvent.union_reflects
#print axioms CountedEvent.union_reflects
#check @CountedEvent.target_reflects
#print axioms CountedEvent.target_reflects
#check @CountedEvent.joint_reflects
#print axioms CountedEvent.joint_reflects
#check @CountedEvent.counted_set
#print axioms CountedEvent.counted_set
#check @CountedEvent.observed_exact
#print axioms CountedEvent.observed_exact
#check @CountedEvent.mass_mono
#print axioms CountedEvent.mass_mono
#check @CountedEvent.mass_all
#print axioms CountedEvent.mass_all
#check @CountedEvent.mass_none
#print axioms CountedEvent.mass_none
#check @CountedEvent.mass_congr_on
#print axioms CountedEvent.mass_congr_on
#check @CountedEvent.member_mass
#print axioms CountedEvent.member_mass
#check @CountedEvent.own_event
#print axioms CountedEvent.own_event
#check @CountedEvent.source_bounds
#print axioms CountedEvent.source_bounds
#check @CountedEvent.target_absent
#print axioms CountedEvent.target_absent
#check @CountedEvent.target_constant
#print axioms CountedEvent.target_constant
#check @CountedEvent.repeat_once
#print axioms CountedEvent.repeat_once
#check @CountedEvent.registry_facts
#print axioms CountedEvent.registry_facts
#check @CountedEvent.wire_iff
#print axioms CountedEvent.wire_iff
#check @CountedEvent.decoded_bounds
#print axioms CountedEvent.decoded_bounds
#check @CountedEvent.rejected_bytes
#print axioms CountedEvent.rejected_bytes
#check @CountedEvent.rejected_node
#print axioms CountedEvent.rejected_node
