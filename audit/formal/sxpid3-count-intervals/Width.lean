import Magnitude
import PowerGap
import Peak

set_option autoImplicit false
open SignedGrid A2 D1Whole
namespace CountEnclosure

private theorem combine_width (e : ℤ) (m two : ℕ × ℕ) (n : ℕ)
    (hm : m.2 ≤ m.1 + 1385) (ht : two.2 ≤ two.1 + 1385)
    (h : -(80*(n:ℤ)) ≤ e ∧ e ≤ 80*(n:ℤ)) :
    (combine e m two).2 - (combine e m two).1 ≤ 1385*(1+80*(n:ℤ)) := by
  have hm' : (m.2:ℤ) ≤ m.1 + 1385 := by exact_mod_cast hm
  have ht' : (two.2:ℤ) ≤ two.1 + 1385 := by exact_mod_cast ht
  unfold combine
  split
  · next hn =>
    simp only
    linarith [mul_le_mul_of_nonpos_left ht' hn.le, h.1]
  · next hn =>
    simp only
    linarith [mul_le_mul_of_nonneg_left ht' (le_of_not_gt hn), h.2]

theorem raw_gap (q : ℚ) (n p : ℕ) (hq : 0 < q) (hp : p ≤ 2048)
    (h : |Real.log (q:ℝ)| ≤ 80 * n * Real.log 2) :
    let r := raw q.num.toNat q.den (N2.internalBits p)
    r.1 ≤ r.2 ∧ r.2 - r.1 ≤ 1385*(1+80*(n:ℤ)) := by
  have hnum := Rat.num_pos.mpr hq
  have ha : 0 < q.num.toNat := by omega
  have hr := raw_correct _ _ (N2.internalBits p) ha q.den_pos
  refine ⟨by exact_mod_cast hr.1.trans hr.2, ?_⟩
  have hi (a b : ℕ) (hd : 0 < b) (hz : 3*a ≤ b) :
      let m := N2.returned a b (N2.internalBits p)
      m.2 ≤ m.1 + 1385 := by
    have hs : 256 ≤ N2.scale (N2.internalBits p) := by
      unfold N2.scale N2.internalBits N2.guardBits
      exact (show 256 ≤ 2^8 by decide).trans (Nat.pow_le_pow_right (by decide) (by omega))
    have hj : 2*N2.count (N2.internalBits p)+1 ≤ 1385 := by
      unfold N2.count N2.up N2.internalBits N2.guardBits
      omega
    exact (inner_width a b _ hd hz hs).trans (Nat.add_le_add_left hj _)
  obtain ⟨h₀,h₁,h₂⟩ := reduced _ _ ha q.den_pos
  unfold raw
  apply combine_width _ _ _ n _ (hi 1 3 (by decide) (by decide)) (exp_bound q n hq h)
  exact hi _ _ (by omega) (by omega)

theorem grid_width (q : ℚ) (n p : ℕ) (hq : 0 < q) (hn : 0 < n) (hp : p ≤ 2048)
    (h : |Real.log (q:ℝ)| ≤ 80 * n * Real.log 2) :
    let r := indices q n p
    0 ≤ r.2 - r.1 ∧ r.2 - r.1 ≤ 2 := by
  by_cases he : q = 1
  · simp [indices, he]
  have hr := raw_gap q n p hq hp h
  simp only [indices, he, ite_false]
  exact (GridProof.counted_envelope _ _ _ (by exact_mod_cast hn) hr.1 hr.2).2

theorem decoded_width (w : Bytes) (rs : Table) (ok : readFile w = some rs)
    (j : Fin 108) (p : ℕ) (hp : p ≤ 2048) :
    let r := indices (coord rs j.val).2.2.2 (total rs) p
    0 ≤ r.2 - r.1 ∧ r.2 - r.1 ≤ 2 := by
  obtain ⟨_, _, _, _, hq⟩ := Decoded.all_positions w rs ok j
  exact grid_width _ _ _ hq (A2.RealValues.sample_positive w rs ok) hp
    (magnitude w rs ok (locate j.val).1 (locate j.val).2.1 (locate j.val).2.2)

end CountEnclosure
