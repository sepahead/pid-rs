import Reduction
import SignedProof

set_option autoImplicit false
namespace CountEnclosure

/-- Convert the reduced argument to the argument of the odd series. -/
theorem mantissa (a b p : ℕ) (hb : 0 < b) (h : b ≤ a) (hh : a ≤ 2*b) :
    let out := N2.returned (a-b) (a+b) p
    (out.1:ℝ) ≤ (2:ℝ)^p * Real.log ((a:ℝ)/b) ∧
      (2:ℝ)^p * Real.log ((a:ℝ)/b) ≤ out.2 := by
  let z := ((a-b:ℕ):ℝ) / ((a+b:ℕ):ℝ)
  have he : (1+z) / (1-z) = (a:ℝ)/b := by
    have hz : z < 1 := by
      unfold z
      rw [div_lt_iff₀ (by positivity), one_mul]
      exact_mod_cast (show a-b < a+b by omega)
    rw [div_eq_div_iff (by linarith) (by positivity)]
    unfold z
    rw [Nat.cast_sub h, Nat.cast_add]
    field_simp
    ring
  rw [← he]
  exact inner _ _ _ (by omega) (by omega)

def combine (e : ℤ) (m two : ℕ × ℕ) : ℤ × ℤ :=
  if e < 0 then (m.1 + e*two.2, m.2 + e*two.1)
  else (m.1 + e*two.1, m.2 + e*two.2)

def raw (a b p : ℕ) : ℤ × ℤ :=
  let e := exponent a b
  let u := top a e
  let v := bot b e
  combine e (N2.returned (u-v) (u+v) p) (N2.returned 1 3 p)

theorem signed_sum (e : ℤ) (m two : ℕ × ℕ) (x y : ℝ)
    (hm : (m.1:ℝ) ≤ x ∧ x ≤ m.2) (ht : (two.1:ℝ) ≤ y ∧ y ≤ two.2) :
    ((combine e m two).1:ℝ) ≤ x + e*y ∧ x + e*y ≤ (combine e m two).2 := by
  unfold combine
  split
  · next hn =>
    have he : (e:ℝ) ≤ 0 := by exact_mod_cast hn.le
    push_cast
    exact ⟨add_le_add hm.1 (mul_le_mul_of_nonpos_left ht.2 he),
      add_le_add hm.2 (mul_le_mul_of_nonpos_left ht.1 he)⟩
  · next hn =>
    have he : (0:ℝ) ≤ e := by exact_mod_cast le_of_not_gt hn
    push_cast
    exact ⟨add_le_add hm.1 (mul_le_mul_of_nonneg_left ht.1 he),
      add_le_add hm.2 (mul_le_mul_of_nonneg_left ht.2 he)⟩

theorem raw_correct (a b p : ℕ) (ha : 0 < a) (hb : 0 < b) :
    ((raw a b p).1 : ℝ) ≤ (2:ℝ)^p * Real.log ((a:ℝ)/b) ∧
      (2:ℝ)^p * Real.log ((a:ℝ)/b) ≤ (raw a b p).2 := by
  let e := exponent a b
  obtain ⟨hv, h, hh⟩ := reduced a b ha hb
  have hm := mantissa _ _ p hv h hh.le
  have ht := mantissa 2 1 p (by decide) (by decide) (by decide)
  norm_num only [Nat.cast_ofNat, Nat.cast_one, div_one] at ht
  have hr := signed_sum e _ _ _ _ hm ht
  have eq : (2:ℝ)^p * Real.log ((top a e:ℝ)/bot b e) +
      (e:ℝ) * (2^p * Real.log 2) = 2^p * Real.log ((a:ℝ)/b) := by
    rw [shift, Real.log_div (by positivity) (by positivity), Real.log_zpow]
    ring
  rw [eq] at hr
  exact hr
end CountEnclosure
