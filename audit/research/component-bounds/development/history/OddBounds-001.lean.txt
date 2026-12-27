import OddShift

/- The two coefficients 3 and 5 come from the derivative of the
   odd primitive. No statistical model of a sensor enters the sum. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem primitive_scale (A B D K x μ : ℝ) :
    x*K*(A+B*(x^2/μ^2)+D*(x^2/μ^2)^2) =
    primitive (K*A) (6*K*B/μ^2) (120*K*D/μ^4) 0 0 x := by
  simp only [primitive, div_eq_mul_inv, ← inv_pow]
  ring

variable {α : Type*}

theorem mix_rule {s : Finset α} (hk : 1 < s.card) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) {u : ℝ} (hu : 0 < u)
    {σ p e l : ℝ} (hr : admissible (3*widthMean s w) (5*widthSecond s w) σ p e l) :
    σ*shiftSum w s 0 u ≤ σ*(centralScale s w u*rule p e l (mixShape s w u)) := by
  let μ := halfRange s w
  let c := u+μ
  let K := kernel s.card c
  have hs := card_pos.mp (show 0 < s.card by omega)
  have hm : 0 < μ := (valid_factors hs hw).1
  have hc : μ < c := by unfold c; linarith
  have hK : 0 < K := kernel_positive (card_pos.mpr hs) (hm.trans hc)
  have hf : differences 3 (mixShape s w u) :=
    mixture_differences s.card (sq_nonneg _) (normalized_pole hm hu)
  obtain ⟨A,B,D,hb,he⟩ := quadratic_bound hf hr
  have hn : 0 < s.card-1 := by omega
  have hd := odd_last s hs w (fun i hi => (hw i hi).le) hu σ
    (K*A) (6*K*B/μ^2) (120*K*D/μ^4) (by
      intro x hx hy
      have hh : -μ ≤ x := by linarith
      rw [primitive_identity hn hm hc hh hy, show s.card-1+1 = s.card by omega,
        ← primitive_scale]
      have ht := mul_le_mul_of_nonneg_left (hb _ (normalized_interval hm hh hy))
        (mul_nonneg hx hK.le)
      rw [mul_left_comm] at ht
      exact ht)
  refine hd.trans_eq ?_
  unfold centralScale
  unfold widthMean widthSecond at he
  unfold K c μ
  rw [mul_left_comm σ, ← he]
  ring

theorem mixture_interval {s : Finset α} (hk : 1 < s.card) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) {u : ℝ} (hu : 0 < u) :
    let a := 3*widthMean s w
    let b := 5*widthSecond s w
    let J := centralScale s w u
    let H := mixShape s w u
    J*lowRule a b H ≤ shiftSum w s 0 u ∧ shiftSum w s 0 u ≤ J*highRule a b H := by
  have hd := mixture_domain hk hw
  have hl := mix_rule hk hw hu (lower_valid hd)
  have hh := mix_rule hk hw hu (upper_valid hd)
  dsimp only [lowRule, highRule]
  constructor <;> linarith

end PidOrder
