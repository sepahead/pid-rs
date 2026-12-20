import SymmetricProof

set_option autoImplicit false
open SymmetricResponse

example (q x h : ℝ) : gap q x h = gap (1 - q) h x := swap q x h

example {q h : ℝ} (a : 0 < q) (b : q < 1) (c : h ∈ Set.Icc 0 (1 - q)) :
    StrictMonoOn (fun x => gap q x h) (Set.Icc 0 q) := strict_first a b c

example {q x : ℝ} (a : 0 < q) (b : q < 1) (c : x ∈ Set.Icc 0 q) :
    StrictMonoOn (gap q x) (Set.Icc 0 (1 - q)) := strict_second a b c

example {q x h : ℝ} (a : 0 < q) (b : q < 1) (c : x ∈ Set.Icc 0 q)
    (d : h ∈ Set.Icc 0 (1 - q)) :
    (0 ≤ gap q x h ∧ gap q x h ≤ gap q q (1 - q)) ∧
    (gap q x h = 0 ↔ x = 0 ∧ h = 0) ∧
    (gap q x h = gap q q (1 - q) ↔ x = q ∧ h = 1 - q) := sharp a b c d

#print axioms SymmetricResponse.swap
#print axioms SymmetricResponse.strict_first
#print axioms SymmetricResponse.strict_second
#print axioms SymmetricResponse.sharp
