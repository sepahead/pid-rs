import LossProof
set_option autoImplicit false
open Price Case

example (c : Case) (m f r : Nat) (live : 0 < m+f+r) (price : m ≤ r) :
    certificate (small c m f r) (variation c m f r) (lookup c m f r) :=
  common c m f r live price

example (a b l : Nat) (h : certificate a b l) : b < a ∨ l < a :=
  alternative a b l h

example (c : Case) (m f r : Nat) (h : wins c m f r) :
    c = drop ∧ 109*r < 30*m := restriction c m f r h

example : wins drop 8 14 1 ∧
    small drop 109 189 30 = variation drop 109 189 30 ∧
    small drop 109 189 30 = lookup drop 109 189 30 := edge

#print axioms Price.common
#print axioms Price.alternative
#print axioms Price.restriction
#print axioms Price.edge
