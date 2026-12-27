import SwitchRate

/- Even where second order wins a pairwise comparison,
   it cannot improve a minimum that includes the rectangle. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

theorem moment_factors {k : ℕ} (hk : 0 < k) {μ v m : ℝ} (hμ : 0 < μ)
    (hv : 0 < v) (hm : 0 ≤ m) (h1 : k = 1 → 5*m = 9*v^2) (h3 : m ≤ 3*v^2) :
    0 ≤ fourthFactor k μ v m ∧ fourthFactor k μ v m ≤ secondFactor k μ v ∧
    2*k*fourthFactor k μ v m ≤ (k+2:ℝ)*secondFactor k μ v := by
  refine ⟨by unfold fourthFactor; positivity, ?_⟩
  by_cases hn : k = 1
  · have he := h1 hn
    subst k
    unfold fourthFactor secondFactor
    norm_num
    constructor <;> field_simp <;> nlinarith
  have hk2 : 2 ≤ (k : ℝ) := by exact_mod_cast (show 2 ≤ k by omega)
  have hc : 2*k*fourthFactor k μ v m ≤ (k+2:ℝ)*secondFactor k μ v := by
    unfold fourthFactor secondFactor
    field_simp
    nlinarith [mul_le_mul_of_nonneg_left h3 (show (0:ℝ) ≤ k+3 by positivity),
      mul_nonneg (sub_nonneg.mpr hk2) (sq_nonneg v)]
  have he : 0 ≤ secondFactor k μ v := by unfold secondFactor; positivity
  exact ⟨le_of_mul_le_mul_left (hc.trans (by nlinarith)) (by positivity), hc⟩

theorem compare_factors {k : ℕ} {c B t : ℝ} (hk : 0 < k)
    (h : c ≤ B) (h2 : 2*k*c ≤ (k+2:ℝ)*B)
    (ht : 0 ≤ t) (ht' : t ≤ 1) : c*(1+t) ≤ (1+2*t/k)*B := by
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  have hf : 0 ≤ (1-t)*(B-c) := mul_nonneg (sub_nonneg.mpr ht') (sub_nonneg.mpr h)
  have he : 0 ≤ t*((k+2:ℝ)*B - 2*k*c) := mul_nonneg ht (sub_nonneg.mpr h2)
  field_simp
  nlinarith [mul_nonneg hk'.le hf]

theorem cutoff_ineq {k : ℕ} {x t : ℝ} (hk : 0 < k) (hx : 0 < x)
    (hy : x < 1) (ht' : t ≤ x^(k+1)) :
    (1+2*t/k)*(1-x^k) < 1-x^(k+2) := by
  have hk' : (0:ℝ) < k := by exact_mod_cast hk
  have hi := one_add_mul_le_pow (show (-2 : ℝ) ≤ x-1 by linarith) k
  have hu : 1-x^k ≤ k*(1-x) := by
    rw [show 1+(x-1) = x by ring] at hi
    linarith
  have ha := mul_le_mul ht' hu (sub_nonneg.mpr (pow_le_one₀ (n := k) hx.le hy.le))
    (by positivity)
  have hb : 0 < (k : ℝ)*x^k*(1-x)^2 := by
    have : 0 < 1-x := sub_pos.mpr hy
    positivity
  rw [pow_succ] at ha
  rw [pow_add]
  field_simp
  linarith

theorem cutoff_data {k : ℕ} {d : ℝ} (hd : 0 < d) :
    0 < (1+d)⁻¹ ∧ (1+d)⁻¹ < 1 ∧ 0 < ((1+2*d)⁻¹)^(k+4) ∧
    ((1+2*d)⁻¹)^(k+4) ≤ ((1+d)⁻¹)^(k+1) := by
  have he : (1+d)⁻¹ < 1 := (inv_lt_one₀ (by linarith : 0 < 1+d)).mpr (by linarith)
  refine ⟨by positivity, he, by positivity, ?_⟩
  exact (pow_le_pow_left₀ (by positivity) (inv_anti₀ (by linarith : 0 < 1+d)
    (by linarith : 1+d ≤ 1+2*d)) (k+4)).trans
      (pow_le_pow_of_le_one (by positivity) he.le (by omega))

theorem compare_cutoff {k : ℕ} (hk : 0 < k) {B c d : ℝ} (hd : 0 < d)
    (h : c ≤ B) (h2 : 2*k*c ≤ (k+2:ℝ)*B)
    (hs : ((1+d)⁻¹)^k + B*d^2 ≤ 1) : comparison k c d < 0 := by
  obtain ⟨hx, hy, ht, ht'⟩ := cutoff_data (k := k) hd
  have he := compare_factors hk h h2 ht.le
    (ht'.trans (pow_le_one₀ hx.le hy.le))
  have hl := mul_le_mul_of_nonneg_right he (sq_nonneg d)
  rw [mul_assoc, mul_assoc] at hl
  have hh : B*d^2 ≤ 1-((1+d)⁻¹)^k := by linarith
  have hf := mul_le_mul_of_nonneg_left hh
    (show (0 : ℝ) ≤ 1+2*((1+2*d)⁻¹)^(k+4)/k by positivity)
  have hc := cutoff_ineq hk hx hy ht'
  apply neg_of_mul_neg_right _ hd.le
  rw [comparison_identity k c hd.le]
  linarith

theorem upperFour_strict {k : ℕ} (hk : 0 < k) {C u μ v m : ℝ}
    (hC : 0 < C) (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (hm : 0 ≤ m)
    (h1 : k = 1 → 5*m = 9*v^2) (h3 : m ≤ 3*v^2)
    (hs : upperTwo k C u μ v ≤ C/u^k) :
    upperFour k C u μ v m < upperTwo k C u μ v := by
  rw [upperTwo_scaled k C hu hμ] at hs
  have hh := le_of_mul_le_mul_left (hs.trans (mul_one (C/u^k)).symm.le)
    (by positivity : 0 < C/u^k)
  obtain ⟨_, h, h2⟩ := moment_factors hk hμ hv hm h1 h3
  have hc := compare_cutoff hk (div_pos hμ hu) h h2 hh
  rw [← sub_neg, endpoint_difference k C hu hμ hv]
  exact mul_neg_of_pos_of_neg (multiplier_positive hk hC hu hμ hv) hc

theorem two_redundant {k : ℕ} (hk : 0 < k) {C u μ v m : ℝ}
    (hC : 0 < C) (hu : 0 < u) (hμ : 0 < μ) (hv : 0 < v) (hm : 0 ≤ m)
    (h1 : k = 1 → 5*m = 9*v^2) (h3 : m ≤ 3*v^2) :
    min (min (C/u^k) (upperFour k C u μ v m)) (upperTwo k C u μ v) =
      min (C/u^k) (upperFour k C u μ v m) := by
  apply min_eq_left
  rcases le_total (C/u^k) (upperTwo k C u μ v) with h | h
  · exact (min_le_left _ _).trans h
  exact (min_le_right _ _).trans (upperFour_strict hk hC hu hμ hv hm h1 h3 h).le

end PidOrder
