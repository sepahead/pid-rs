import TaylorPolynomial

/- Use the alternating sum itself as an antiderivative.
   Each insertion consumes one derivative and one interval. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

variable {α : Type*}

def shiftPair (s : Finset α) (w : α → ℝ) (n : ℕ) (c x : ℝ) : ℝ :=
  (shiftSum w s n (c-halfRange s w-x) + shiftSum w s n (c-halfRange s w+x))/2

def shiftPrimitive (s : Finset α) (w : α → ℝ) (n : ℕ) (c x : ℝ) : ℝ :=
  (shiftSum w s n (c-halfRange s w-x) - shiftSum w s n (c-halfRange s w+x))/2

theorem shiftPrimitive_deriv (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    (n : ℕ) {c x : ℝ} (hl : 0 < c-halfRange s w-x) (hr : 0 < c-halfRange s w+x) :
    HasDerivAt (shiftPrimitive s w n c) (shiftPair s w (n+1) c x) x := by
  have ha := (shift_slope s hw n hl).comp x ((hasDerivAt_id' x).const_sub (c-halfRange s w))
  have hb := (shift_slope s hw n hr).comp x ((hasDerivAt_id' x).const_add (c-halfRange s w))
  unfold shiftPrimitive
  simpa [shiftPair, Function.comp_def] using (ha.fun_sub hb).div_const 2

theorem shiftPrimitive_difference [DecidableEq α] (s : Finset α) (w : α → ℝ) {i : α}
    (hi : i ∉ s) (n : ℕ) (c x : ℝ) :
    shiftPrimitive s w n c (x+w i/2) - shiftPrimitive s w n c (x-w i/2) =
    shiftPair (insert i s) w n c x := by
  unfold shiftPrimitive shiftPair
  rw [half_insert s w hi, shift_insert _ _ _ _ hi, shift_insert _ _ _ _ hi]
  ring_nf

theorem shift_majorant (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {k n : ℕ} (hk : n+s.card = k) {c μ σ a b d : ℝ} (hc : μ < c)
    (hp : ∀ y, -μ ≤ y → y ≤ μ → σ*paired k c y ≤ a+b*y^2/2+d*y^4/24)
    {x : ℝ} (hl : -μ+halfRange s w ≤ x) (hr : x ≤ μ-halfRange s w) :
    σ*shiftPair s w n c x ≤ (∏ j ∈ s, w j) *
      majorant a b d (variance s w) (centralFour s w) x := by
  classical
  induction s using Finset.induction_on generalizing n x with
  | empty =>
    simp only [card_empty, add_zero] at hk
    subst n
    simp [halfRange] at hl hr
    simpa [shiftPair, shiftSum, majorant, halfRange, variance, centralFour, paired]
      using hp x hl hr
  | @insert i t hi ih =>
    have hw' : ∀ j ∈ t, 0 ≤ w j := fun j hj => hw j (mem_insert_of_mem hj)
    have wi := hw i (mem_insert_self ..)
    rw [card_insert_of_notMem hi] at hk
    rw [half_insert t w hi] at hl hr
    have hab : x-w i/2 ≤ x+w i/2 := by linarith
    have hs := derivative_order hab
      (f := fun z => σ*shiftPrimitive t w n c z)
      (f' := fun z => σ*shiftPair t w (n+1) c z)
      (g := fun z => (∏ j ∈ t, w j)*primitive a b d (variance t w) (centralFour t w) z)
      (g' := fun z => (∏ j ∈ t, w j)*majorant a b d (variance t w) (centralFour t w) z)
      (fun z hz => (shiftPrimitive_deriv t w hw' n
        (show 0 < c-halfRange t w-z by linarith [hz.2]) (by linarith [hz.1])).const_mul σ)
      (fun z _ => (primitive_deriv _ _ _ _ _ z).const_mul _)
      (fun z hz => ih hw' (n := n+1) (by omega) (by linarith [hz.1]) (by linarith [hz.2]))
    rw [← mul_sub, shiftPrimitive_difference t w hi, step_scaled t w hi] at hs
    exact hs

theorem centered_majorant (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {u : ℝ} (hu : 0 < u) (σ a b d : ℝ)
    (hp : ∀ y, -(halfRange s w) ≤ y → y ≤ halfRange s w →
      σ*paired s.card (u+halfRange s w) y ≤ a+b*y^2/2+d*y^4/24) :
    σ*shiftSum w s 0 u ≤
      (∏ j ∈ s, w j)*(a+b*variance s w/2+d*centralFour s w/24) := by
  have hs := shift_majorant s w hw (Nat.zero_add s.card)
    (show halfRange s w < u+halfRange s w by linarith) hp
    (show -halfRange s w + halfRange s w ≤ 0 by linarith) (by linarith)
  simpa [shiftPair, majorant] using hs

end PidOrder
