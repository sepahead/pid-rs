import RationalPair

/- A quadratic inequality on the unit interval implies an inequality
   for the actual finite sum, with both signs distinguished. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem normalized_interval {μ x : ℝ} (hm : 0 < μ) (hx : -μ ≤ x) (hy : x ≤ μ) :
    x^2/μ^2 ∈ Set.Icc (0:ℝ) 1 :=
  ⟨by positivity, (div_le_one (by positivity)).mpr
    (by nlinarith [mul_nonneg (show 0 ≤ μ+x by linarith) (sub_nonneg.mpr hy)])⟩

theorem normalized_pole {μ u : ℝ} (hm : 0 < μ) (hu : 0 < u) : (μ/(u+μ))^2 < 1 := by
  have he : μ/(u+μ) < 1 := (div_lt_one (by positivity)).mpr (by linarith)
  have hp : 0 < μ/(u+μ) := by positivity
  nlinarith

theorem quadratic_scale (A B D K x μ : ℝ) :
    K*(A+B*(x^2/μ^2)+D*(x^2/μ^2)^2) =
    K*A+(2*K*B/μ^2)*x^2/2+(24*K*D/μ^4)*x^4/24 := by
  simp only [div_eq_mul_inv, ← inv_pow]
  ring

variable {α : Type*}

def centralScale (s : Finset α) (w : α → ℝ) (u : ℝ) : ℝ :=
  (∏ i ∈ s, w i)*kernel s.card (u+halfRange s w)

def baseShape (s : Finset α) (w : α → ℝ) (u : ℝ) : ℝ → ℝ :=
  basicFunction s.card ((halfRange s w/(u+halfRange s w))^2)

def mixShape (s : Finset α) (w : α → ℝ) (u : ℝ) : ℝ → ℝ :=
  mixtureFunction s.card ((halfRange s w/(u+halfRange s w))^2)

theorem basic_rule {s : Finset α} (hs : s.Nonempty) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) {u : ℝ} (hu : 0 < u)
    {σ p e l : ℝ} (hr : admissible (widthMean s w) (widthSecond s w) σ p e l) :
    σ*shiftSum w s 0 u ≤ σ*(centralScale s w u*rule p e l (baseShape s w u)) := by
  let μ := halfRange s w
  let c := u+μ
  let K := kernel s.card c
  have hk := card_pos.mpr hs
  have hm : 0 < μ := (valid_factors hs hw).1
  have hc : μ < c := by unfold c; linarith
  have hK : 0 < K := kernel_positive hk (hm.trans hc)
  have hf : differences 3 (baseShape s w u) :=
    basic_differences s.card (sq_nonneg _) (normalized_pole hm hu)
  obtain ⟨A,B,D,hb,he⟩ := quadratic_bound hf hr
  have hd := centered_majorant s w (fun i hi => (hw i hi).le) hu σ
    (K*A) (2*K*B/μ^2) (24*K*D/μ^4) (by
      intro x hx hy
      rw [basic_identity hk hm hc hx hy, ← quadratic_scale]
      have ht := mul_le_mul_of_nonneg_left (hb _ (normalized_interval hm hx hy)) hK.le
      rw [mul_left_comm] at ht
      exact ht)
  refine hd.trans_eq ?_
  unfold centralScale
  unfold widthMean widthSecond at he
  unfold K c μ
  rw [mul_left_comm σ, ← he]
  ring

theorem basic_interval {s : Finset α} (hs : s.Nonempty) {w : α → ℝ}
    (hw : ∀ i ∈ s, 0 < w i) {u : ℝ} (hu : 0 < u) :
    let a := widthMean s w
    let b := widthSecond s w
    let J := centralScale s w u
    let F := baseShape s w u
    J*lowRule a b F ≤ shiftSum w s 0 u ∧ shiftSum w s 0 u ≤ J*highRule a b F := by
  have hd := basic_domain hs hw
  have hl := basic_rule hs hw hu (lower_valid hd)
  have hh := basic_rule hs hw hu (upper_valid hd)
  dsimp only [lowRule, highRule]
  constructor <;> linarith

end PidOrder
