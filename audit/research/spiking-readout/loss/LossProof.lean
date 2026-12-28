import Prices
set_option autoImplicit false
namespace Price
open Case

theorem common (c : Case) (m f r : Nat) (live : 0 < m+f+r) (price : m ≤ r) :
    certificate (small c m f r) (variation c m f r) (lookup c m f r) := by
  cases c <;> simp only [certificate, small, variation, lookup] <;> omega

theorem alternative (a b l : Nat) (h : certificate a b l) : b < a ∨ l < a := by
  unfold certificate at h
  omega

theorem restriction (c : Case) (m f r : Nat) (h : wins c m f r) :
    c = drop ∧ 109*r < 30*m := by
  cases c <;> simp only [wins, small, variation, lookup] at h
  · omega
  · exact ⟨rfl, by omega⟩
  · omega

theorem edge : wins drop 8 14 1 ∧
    small drop 109 189 30 = variation drop 109 189 30 ∧
    small drop 109 189 30 = lookup drop 109 189 30 := by
  unfold wins
  decide

end Price
