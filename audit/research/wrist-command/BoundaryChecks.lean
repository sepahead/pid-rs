import BoundaryProof

set_option autoImplicit false
open ExportCheck

example (D : Domain) (r : Field → Nat) (absent : r .label = 0) (q : Nat) :
    Supplies D r q ↔
      (Sent D r ∧ r .request = q) ∨
      (Calculable D r ∧ level (r .first) (r .second) = q) := answerSet D r absent q

example (D : Domain) (r : Field → Nat) (absent : r .label = 0)
    (sent eligible : Bool) (hs : sent = true ↔ Sent D r) (hc : eligible = true ↔ Calculable D r)
    (q : Nat) :
    selectAnswer (r .request) (level (r .first) (r .second)) sent eligible = some q ↔
    OnlyAnswer D r q := partialRecovery D r absent sent eligible hs hc q

example {D : Domain} (s : State D) (a : Group) (r : Field → Nat)
    (h : Fits s a r) (ok : CheckRow r ∨ r .second ≠ r .west) : r .request = command s := differentCopies s a r h ok

example : (∀ u v : Nat, residue u v < 51) ∧ TwoInput residue := twoInputUpper

example (g : Nat → Nat → Nat) (h : TwoInput g) :
    ∀ i j : Fin 51, g i.val 0 = g j.val 0 → i = j := twoInputLower g h

example : ¬ ∃ f : Nat → Nat, ∀ s : State broad, residue s.u s.v = f (command s) := moreThanCommand

example : upper 20 = 15466 ∧ Refires 0 40 := attainableEnvelope

#print axioms ExportCheck.answerSet
#print axioms ExportCheck.partialRecovery
#print axioms ExportCheck.differentCopies
#print axioms ExportCheck.twoInputUpper
#print axioms ExportCheck.twoInputLower
#print axioms ExportCheck.moreThanCommand
#print axioms ExportCheck.attainableEnvelope
