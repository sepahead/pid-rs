import Quadrature

/- A centered average of a derivative difference is a centered
   difference of one order lower. Its vanishing constant fixes
   the value at zero. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem primitive_identity {n : ℕ} (hn : 0 < n) {μ c x : ℝ} (hm : 0 < μ)
    (hc : μ < c) (hx : -μ ≤ x) (hy : x ≤ μ) :
    offsetSlope n c x = x*kernel (n+1) c * mixtureFunction (n+1) ((μ/c)^2) (x^2/μ^2) := by
  have hs := scaled_square hm x c
  obtain ⟨hl,hr⟩ := inverse_powers n (hm.trans hc) (by linarith) (by linarith) hs
  obtain ⟨h1,h2⟩ := power_pair n hs
  have he : n.factorial = n*(n-1).factorial := by
    cases n with
    | zero => omega
    | succ k => simp [Nat.factorial_succ]
  rw [offsetSlope, (kernel_orders hn _).1, (kernel_orders hn _).1,
    (kernel_orders (Nat.succ_pos n) _).1, mixtureFunction]
  simp only [Nat.succ_sub_one, he, Nat.cast_mul, div_eq_mul_inv] at hl hr h1 h2 ⊢
  rw [hl,hr,h1,h2,pow_succ c n,mul_inv]
  have hi : (n : ℝ)*(n : ℝ)⁻¹ = 1 := mul_inv_cancel₀ (by positivity)
  linear_combination
    -x * ((n-1).factorial : ℝ) * (c^n)⁻¹ * c⁻¹ *
    (evenOdd n ((μ*c⁻¹)^2*(x^2*(μ^2)⁻¹))).2 *
    ((1-(μ*c⁻¹)^2*(x^2*(μ^2)⁻¹))⁻¹)^n * hi

def secondPrimitive (a b d v m x : ℝ) : ℝ :=
  (a+b*v/2+d*m/24)*x^2/2 + (b/2+d*v/4)*x^4/12 + d*x^6/720

theorem secondPrimitive_deriv (a b d v m x : ℝ) :
    HasDerivAt (secondPrimitive a b d v m) (primitive a b d v m x) x := by
  unfold secondPrimitive
  convert (((((hasDerivAt_id' x).fun_pow 2).const_mul (a+b*v/2+d*m/24)).div_const 2).fun_add
    ((((hasDerivAt_id' x).fun_pow 4).const_mul (b/2+d*v/4)).div_const 12)).fun_add
      ((((hasDerivAt_id' x).fun_pow 6).const_mul d).div_const 720) using 1
  norm_num [primitive]
  ring

theorem secondPrimitive_even (a b d v m x : ℝ) :
    secondPrimitive a b d v m (-x) = secondPrimitive a b d v m x := by
  unfold secondPrimitive
  ring

theorem primitive_odd (a b d v m x : ℝ) :
    primitive a b d v m (-x) = -primitive a b d v m x := by
  unfold primitive
  ring

variable {α : Type*}

theorem derivative_step [DecidableEq α] (s : Finset α) (w : α → ℝ) {i : α} (hi : i ∉ s)
    (a b d x : ℝ) :
    (∏ j ∈ s, w j) * secondPrimitive a b d (variance s w) (centralFour s w) (x+w i/2) -
    (∏ j ∈ s, w j) * secondPrimitive a b d (variance s w) (centralFour s w) (x-w i/2) =
    (∏ j ∈ insert i s, w j) *
      primitive a b d (variance (insert i s) w) (centralFour (insert i s) w) x := by
  rw [prod_insert hi, variance_insert s w hi, fourth_insert s w hi]
  unfold secondPrimitive primitive
  ring

theorem shiftPair_deriv (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) {c x : ℝ} (hl : 0 < c-halfRange s w-x) (hr : 0 < c-halfRange s w+x) :
    HasDerivAt (shiftPair s w n c) (shiftPrimitive s w (n+1) c x) x := by
  have ha := (shift_slope s hw n hl).comp x ((hasDerivAt_id' x).const_sub (c-halfRange s w))
  have hb := (shift_slope s hw n hr).comp x ((hasDerivAt_id' x).const_add (c-halfRange s w))
  unfold shiftPair
  simpa [shiftPrimitive, Function.comp_def, sub_eq_add_neg] using (ha.fun_add hb).div_const 2

theorem shiftPair_difference [DecidableEq α] (s : Finset α) (w : α → ℝ) {i : α}
    (hi : i ∉ s) (n : ℕ) (c x : ℝ) :
    shiftPair s w n c (x+w i/2) - shiftPair s w n c (x-w i/2) =
    shiftPrimitive (insert i s) w n c x := by
  unfold shiftPrimitive shiftPair
  rw [half_insert s w hi, shift_insert _ _ _ _ hi, shift_insert _ _ _ _ hi]
  ring_nf

theorem shiftPair_even (s : Finset α) (w : α → ℝ) (n : ℕ) (c x : ℝ) :
    shiftPair s w n c (-x) = shiftPair s w n c x := by
  simp [shiftPair, sub_eq_add_neg, add_comm]

theorem shiftPrimitive_odd (s : Finset α) (w : α → ℝ) (n : ℕ) (c x : ℝ) :
    shiftPrimitive s w n c (-x) = -shiftPrimitive s w n c x := by
  unfold shiftPrimitive
  rw [sub_neg_eq_add, ← sub_eq_add_neg]
  ring

end PidOrder
