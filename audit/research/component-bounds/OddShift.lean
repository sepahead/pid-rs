import OddPrimitive

/- A primitive that is nonnegative on a centered half interval need
   not have a nonnegative derivative. Integrate the primitive itself
   between the absolute lower endpoint and the upper endpoint. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

variable {α : Type*}

theorem odd_step (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {k n : ℕ} (hk : n+s.card = k) {c μ σ a b d : ℝ} (hc : μ < c)
    (hp : ∀ y, 0 ≤ y → y ≤ μ →
      σ*offsetSlope k c y ≤ primitive a b d 0 0 y)
    {x : ℝ} (hl : 0 ≤ x) (hr : x ≤ μ-halfRange s w) :
    σ*shiftPrimitive s w n c x ≤ (∏ j ∈ s, w j) *
      primitive a b d (variance s w) (centralFour s w) x := by
  classical
  induction s using Finset.induction_on generalizing n x with
  | empty =>
    simp only [card_empty, add_zero] at hk
    subst n
    simp [halfRange] at hr
    simpa [shiftPrimitive, shiftSum, halfRange, variance, centralFour, offsetSlope]
      using hp x hl hr
  | @insert i t hi ih =>
    have hw' : ∀ j ∈ t, 0 ≤ w j := fun j hj => hw j (mem_insert_of_mem hj)
    have wi := hw i (mem_insert_self ..)
    rw [card_insert_of_notMem hi] at hk
    rw [half_insert t w hi] at hr
    have hab : |x-w i/2| ≤ x+w i/2 := abs_le.mpr ⟨by linarith, by linarith⟩
    have hz0 : 0 ≤ |x-w i/2| := abs_nonneg _
    have hs := derivative_order hab
      (f := fun z => σ*shiftPair t w n c z)
      (f' := fun z => σ*shiftPrimitive t w (n+1) c z)
      (g := fun z => (∏ j ∈ t, w j)*secondPrimitive a b d (variance t w) (centralFour t w) z)
      (g' := fun z => (∏ j ∈ t, w j)*primitive a b d (variance t w) (centralFour t w) z)
      (fun z hz => (shiftPair_deriv t w hw' n
        (show 0 < c-halfRange t w-z by linarith [hz.2]) (by linarith [hz.1])).const_mul σ)
      (fun z _ => (secondPrimitive_deriv _ _ _ _ _ z).const_mul _)
      (fun z hz => ih hw' (n := n+1) (by omega) (hz0.trans hz.1) (by linarith [hz.2]))
    have he : shiftPair t w n c |x-w i/2| = shiftPair t w n c (x-w i/2) := by
      rcases le_total 0 (x-w i/2) with h | h
      · rw [abs_of_nonneg h]
      rw [abs_of_nonpos h, shiftPair_even]
    have hb : secondPrimitive a b d (variance t w) (centralFour t w) |x-w i/2| =
        secondPrimitive a b d (variance t w) (centralFour t w) (x-w i/2) := by
      rcases le_total 0 (x-w i/2) with h | h
      · rw [abs_of_nonneg h]
      rw [abs_of_nonpos h, secondPrimitive_even]
    rw [he, hb, ← mul_sub, shiftPair_difference t w hi, derivative_step t w hi] at hs
    exact hs

theorem odd_last (s : Finset α) (hs : s.Nonempty) (w : α → ℝ)
    (hw : ∀ i ∈ s, 0 ≤ w i) {u : ℝ} (hu : 0 < u) (σ a b d : ℝ)
    (hp : ∀ y, 0 ≤ y → y ≤ halfRange s w →
      σ*offsetSlope (s.card-1) (u+halfRange s w) y ≤ primitive a b d 0 0 y) :
    σ*shiftSum w s 0 u ≤
      (∏ j ∈ s, w j)*(a+b*variance s w/2+d*centralFour s w/24) := by
  classical
  obtain ⟨i,hi⟩ := hs
  have wi := hw i hi
  let t := s.erase i
  have he : i ∉ t := notMem_erase i s
  have ht : insert i t = s := insert_erase hi
  have hw' : ∀ j ∈ t, 0 ≤ w j := fun j hj => hw j (mem_erase.mp hj).2
  have hr : halfRange s w = halfRange t w+w i/2 := ht ▸ half_insert t w he
  let c := u+halfRange s w
  have hm : halfRange s w < c := by unfold c; linarith
  have hc : 0+t.card = s.card-1 := by rw [zero_add, card_erase_of_mem hi]
  have hb := odd_step t w hw' hc hm hp (show 0 ≤ w i/2 by linarith) (by linarith)
  have hl := shiftPrimitive_difference t w he 0 c 0
  have hh := step_scaled t w he a b d 0
  rw [zero_add,zero_sub,shiftPrimitive_odd,ht] at hl
  rw [zero_add,zero_sub,primitive_odd,ht] at hh
  have ht' : shiftPair s w 0 c 0 = shiftSum w s 0 u := by simp [shiftPair, c]
  rw [ht'] at hl
  rw [← hl, show a+b*variance s w/2+d*centralFour s w/24 =
    majorant a b d (variance s w) (centralFour s w) 0 by simp [majorant], ← hh]
  linarith

end PidOrder
