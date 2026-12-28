import PolicyProof

set_option autoImplicit false
open ExportCheck

example {D : Domain} (s : State D) :
    CheckRow (fields (fun _ => 0) s) := unchanged s

example {D : Domain} (s : State D) (a : Group) (r : Field → Nat)
    (h : Fits s a r) (ok : CheckRow r) : r .request = command s := accepted s a r h ok

example {D : Domain} (s : State D) (a : Group) (r : Field → Option Nat)
    (h : Erased s a r) : fill r = some (command s) := erasure s a r h

example : ∃ (s : State limited) (r : Field → Nat),
    r .west = s.v ∧ CheckRow r ∧ r .request ≠ command s := jointError

#print axioms ExportCheck.unchanged
#print axioms ExportCheck.accepted
#print axioms ExportCheck.erasure
#print axioms ExportCheck.jointError
