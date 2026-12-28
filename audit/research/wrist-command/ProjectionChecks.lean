import ProjectionProof

set_option autoImplicit false
open ExportCheck

example {S I V G T : Type} (read : S → I → V) (target : S → T)
    (keep : G → I → Prop) :
    UniqueTarget read target keep ↔ Intersections read target keep := survivors read target keep

example (n : Nat) (m : Nat → Nat) (h0 : m 0 = 0)
    (hs : ∀ i, i < n → m (i+1) ≤ step (m i)) (h : 15000 ≤ m n) :
    20 ≤ n := recharge n m h0 hs h

example (a b c d e f lo hi : Nat) (hl : lo < a) (hh : f ≤ hi)
    (hw : hi ≤ lo + 200) (p : Refires a b) (q : Refires b c)
    (r : Refires c d) (s : Refires d e) (t : Refires e f) : False := noSix a b c d e f lo hi hl hh hw p q r s t

example (x y z : Nat) :
    min 100 (50 - 10*z - x + 10*y) = level (min 50 (x + 10*z)) (min 10 y) := ordered x y z

example (u v : Nat) :
    limited u v ↔ ∃ x y z : Nat, x ≤ 5 ∧ y ≤ 5 ∧ z ≤ 10 ∧
      u = min 50 (x + 10*z) ∧ v = min 10 y := possiblePairs u v

example (D : Domain) (f : Nat → Nat) :
    Recovers D f ↔ TestBoth D f := twoTests D f

example (s : State limited) :
    command s = 50 + 10*s.v - s.u ∧
    index (command s) = 30 + 6*s.v - (6*(s.u / 10) + s.u % 10) ∧
    index (command s) ≤ 60 ∧ input (60 - index (command s)) = 100 - command s := ranking s

example : (∀ q : Nat, code q < 31) ∧ Recovers limited code := thirtyOne

example (f : Nat → Nat) (h : Recovers limited f) :
    ∀ i j : Fin 31, f (50 - input i.val) = f (50 - input j.val) → i = j := needThirtyOne f h

example : Recovers limited (fun n => n % 64) ∧
    ¬ Recovers limited (fun n => n % 32) := lowBits

example : (∀ q : Nat, reserve q < 52) ∧ Recovers broad reserve := fiftyTwo

example (f : Nat → Nat) (h : Recovers broad f) :
    (∀ i j : Fin 51, f i.val = f j.val → i = j) ∧ (∀ i : Fin 51, f i.val ≠ f 100) := needFiftyTwo f h

example : ¬ Recovers broad (fun n => n % 64) ∧ ¬ Recovers broad code := outside

#print axioms ExportCheck.survivors
#print axioms ExportCheck.recharge
#print axioms ExportCheck.noSix
#print axioms ExportCheck.ordered
#print axioms ExportCheck.possiblePairs
#print axioms ExportCheck.twoTests
#print axioms ExportCheck.ranking
#print axioms ExportCheck.thirtyOne
#print axioms ExportCheck.needThirtyOne
#print axioms ExportCheck.lowBits
#print axioms ExportCheck.fiftyTwo
#print axioms ExportCheck.needFiftyTwo
#print axioms ExportCheck.outside
