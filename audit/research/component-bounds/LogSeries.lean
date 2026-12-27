import Nested

/- Bound the derivative of the omitted odd powers on the whole
   interval with the denominator at its right endpoint. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

def halfOdd (n : ℕ) (z : ℝ) : ℝ :=
  ∑ i ∈ range n, z^(2*i+1)/(2*(i:ℝ)+1)

def halfError (n : ℕ) (z : ℝ) : ℝ :=
  1/2*Real.log ((1+z)/(1-z)) - halfOdd n z

def oddCap (n : ℕ) (z : ℝ) : ℝ :=
  z^(2*n+1)/((2*(n:ℝ)+1)*(1-z^2))

theorem error_derivative (n : ℕ) {y : ℝ} (hl : 0 ≤ y) (hu : y < 1) :
    HasDerivAt (halfError n) ((y^2)^n/(1-y^2)) y :=
  Real.hasDerivAt_half_log_one_add_div_one_sub_sub_sum_range n (by linarith) hu

theorem cap_derivative (n : ℕ) (y z : ℝ) :
    HasDerivAt (fun x => x^(2*n+1)/((2*(n:ℝ)+1)*(1-z^2))) ((y^2)^n/(1-z^2)) y := by
  apply ((hasDerivAt_pow (2*n+1) y).div_const ((2*(n:ℝ)+1)*(1-z^2))).congr_deriv
  simp only [Nat.add_sub_cancel, Nat.cast_add, Nat.cast_one, Nat.cast_mul,
    Nat.cast_ofNat, pow_mul]
  rw [div_mul_eq_div_div, mul_div_cancel_left₀ _ (by positivity)]

theorem odd_error (n : ℕ) {z : ℝ} (hl : 0 ≤ z) (hu : z < 1) :
    0 ≤ halfError n z ∧ halfError n z ≤ oddCap n z ∧
    (0 < z → 0 < halfError n z ∧ halfError n z < oddCap n z) := by
  rcases hl.eq_or_lt with he | hp
  · subst z
    simp [halfError, halfOdd, oddCap]
  have h1 := Real.sum_range_le_log_div hl hu (n+1)
  rw [sum_range_succ] at h1
  have h2 : 0 < z^(2*n+1)/(2*(n:ℝ)+1) := by positivity
  have h3 : 0 < halfError n z := by unfold halfError halfOdd; linarith
  have hz : 0 < 1-z^2 := by nlinarith
  have h4 := derivative_strict hl
    (f := halfError n) (f' := fun x => (x^2)^n/(1-x^2))
    (g := fun x => x^(2*n+1)/((2*(n:ℝ)+1)*(1-z^2))) (g' := fun x => (x^2)^n/(1-z^2))
    (fun x hx => error_derivative n hx.1 (hx.2.trans_lt hu))
    (fun x _ => cap_derivative n x z)
    (fun x hx => div_le_div_of_nonneg_left (pow_nonneg (sq_nonneg _) _) hz
      (by nlinarith [hx.1,hx.2]))
    ⟨z/2, ⟨by linarith, by linarith⟩,
      div_lt_div_of_pos_left (by positivity) hz (by nlinarith)⟩
  have he : halfError n 0 = 0 := by simp [halfError, halfOdd]
  have h5 : halfError n z < oddCap n z := by simpa [he, oddCap] using h4
  exact ⟨h3.le,h5.le,fun _ => ⟨h3,h5⟩⟩

theorem lower_first {z : ℝ} (hz : 0 ≤ z) {n : ℕ} (hn : 0 < n) :
    z ≤ halfOdd n z := by
  have he := single_le_sum (s := range n)
    (f := fun i : ℕ => z^(2*i+1)/(2*(i:ℝ)+1))
    (fun i _ => by positivity) (mem_range.mpr hn)
  simpa [halfOdd] using he

def widthBudget (n : ℕ) : ℝ := 9/(16*(2*(n:ℝ)+1)*9^n)

theorem odd_width {n : ℕ} (hn : 0 < n) {z : ℝ} (hl : 0 ≤ z) (hu : z ≤ 1/3) :
    oddCap n z ≤ 2*widthBudget n*halfOdd n z := by
  have h1 : z^2 ≤ 1/9 := by nlinarith
  have h2 : 0 < (1:ℝ)-z^2 := by linarith
  have h3 := pow_le_pow_left₀ (sq_nonneg z) h1 n
  rw [div_pow,one_pow] at h3
  have he := mul_le_mul_of_nonneg_right h3 hl
  have ha : ((1:ℝ)/9^n)*z ≤ 2*widthBudget n*z*((2*n+1)*(1-z^2)) := by
    unfold widthBudget
    field_simp
    nlinarith [mul_le_mul_of_nonneg_right h1 hl]
  have ho : oddCap n z ≤ 2*widthBudget n*z := by
    rw [oddCap, pow_succ, pow_mul]
    exact (div_le_iff₀ (by positivity)).mpr (he.trans ha)
  have hw : 0 < widthBudget n := by unfold widthBudget; positivity
  exact ho.trans (mul_le_mul_of_nonneg_left (lower_first hl hn) (by positivity))

end PidOrder
