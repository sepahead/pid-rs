import TaylorShift

/- Upper and lower bounds from the paired derivative comparison,
   then from the same maximal uncovered masses as in localization. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem paired_second (k : ℕ) {c μ σ b : ℝ} (hc : μ < c)
    (hb : ∀ x ∈ Set.Icc 0 μ, σ*paired (k+2) c x ≤ b)
    {x : ℝ} (hx : -μ ≤ x) (hy : x ≤ μ) :
    σ*paired k c x ≤ σ*kernel k c + b*x^2/2 + 0*x^4/24 := by
  exact twice_derivative k hc (fun z hz => by simpa using hb z hz) hx hy

theorem paired_fourth (k : ℕ) {c μ σ d : ℝ} (hc : μ < c)
    (hd : ∀ x ∈ Set.Icc 0 μ, σ*paired (k+4) c x ≤ d)
    {x : ℝ} (hx : -μ ≤ x) (hy : x ≤ μ) :
    σ*paired k c x ≤ σ*kernel k c + (σ*kernel (k+2) c)*x^2/2 + d*x^4/24 := by
  refine twice_derivative k hc (fun z hz => ?_) hx hy
  simpa using paired_second (k+2) hc hd (x := z) (by linarith [hz.1, hz.2]) hz.2

theorem paired_lower (k : ℕ) {x u μ : ℝ} (hu : 0 < u) (hx : x ∈ Set.Icc 0 μ) :
    -1*paired k (u+μ) x ≤ -kernel k (u+μ) := by
  have he := paired_mono k le_rfl hx.1 (show x < u+μ by linarith [hx.2])
  rw [paired_zero] at he
  linarith

theorem paired_upper (k : ℕ) {x u μ : ℝ} (hu : 0 < u) (hx : x ∈ Set.Icc 0 μ) :
    1*paired k (u+μ) x ≤ paired k (u+μ) μ := by
  rw [one_mul]
  exact paired_mono k hx.1 hx.2 (by linarith)

theorem paired_cap (k : ℕ) (hk : 0 < k) {u μ : ℝ} (hu : 0 < u) (hm : 0 ≤ μ) :
    paired k (u+μ) μ ≤ kernel k u := by
  simp only [paired, add_sub_cancel_right]
  linarith [kernel_decreasing hk hu (show u ≤ u+μ+μ by linarith)]

variable {α : Type*}

theorem shift_second (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {u : ℝ} (hu : 0 < u) :
    let k := s.card
    let μ := halfRange s w
    let v := variance s w
    let P := ∏ i ∈ s, w i
    P*(kernel k (u+μ)+kernel (k+2) (u+2*μ)*v/2) ≤ shiftSum w s 0 u ∧
    shiftSum w s 0 u ≤ P*(kernel k (u+μ)+kernel (k+2) u*v/2) := by
  have hm : 0 ≤ halfRange s w := div_nonneg (sum_nonneg hw) (by norm_num)
  have hc : halfRange s w < u+halfRange s w := by linarith
  have hp := prod_nonneg hw
  have hv : 0 ≤ variance s w :=
    div_nonneg (sum_nonneg fun _ _ => sq_nonneg _) (by norm_num)
  have hl := centered_majorant s w hw hu _ _ _ _
    (fun _ hx hy => paired_second s.card hc
      (fun _ hz => paired_lower (s.card+2) hu hz) hx hy)
  have hh := centered_majorant s w hw hu _ _ (kernel (s.card+2) u) _
    (fun _ hx hy => paired_second s.card hc
      (fun _ hz => (paired_upper (s.card+2) hu hz).trans
        (paired_cap (s.card+2) (by omega) hu hm)) hx hy)
  have he := kernel_decreasing (show 0 < s.card+2 by omega) (add_pos_of_pos_of_nonneg hu hm)
    (show u+halfRange s w ≤ u+2*halfRange s w by linarith)
  dsimp only
  constructor
  · linarith [mul_le_mul_of_nonneg_left (mul_le_mul_of_nonneg_right he hv) hp]
  · linarith

theorem shift_fourth (s : Finset α) (w : α → ℝ) (hw : ∀ i ∈ s, 0 ≤ w i)
    {u : ℝ} (hu : 0 < u) :
    let k := s.card
    let μ := halfRange s w
    let m := centralFour s w
    let P := ∏ i ∈ s, w i
    let r := kernel k (u+μ)+kernel (k+2) (u+μ)*variance s w/2
    P*(r+kernel (k+4) (u+μ)*m/24) ≤ shiftSum w s 0 u ∧
    shiftSum w s 0 u ≤ P*(r+paired (k+4) (u+μ) μ*m/24) := by
  have hc : halfRange s w < u+halfRange s w := by linarith
  have hl := centered_majorant s w hw hu _ _ _ _
    (fun _ hx hy => paired_fourth s.card hc
      (fun _ hz => paired_lower (s.card+4) hu hz) hx hy)
  have hh := centered_majorant s w hw hu _ _ _ _
    (fun _ hx hy => paired_fourth s.card hc
      (fun _ hz => paired_upper (s.card+4) hu hz) hx hy)
  dsimp only
  constructor <;> linarith

end PidOrder
