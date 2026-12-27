import StrictPrimitive

/- Integrate a supporting polynomial, then evaluate it on a second
   two-point law. The nonconstant radius contributes strictly. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

theorem compare_rules {a b σ p e l : ℝ} (hr : admissible a b σ p e l)
    (hl : 0 < l) {f : ℝ → ℝ} {A B D : ℝ} (hp : σ*f p < A+B*p+D*p^2)
    (he : σ*f e ≤ A+B*e+D*e^2) :
    σ*rule p e l f < A+B*a+D*b := by
  obtain ⟨_,_,hw,ha,hb,_⟩ := hr
  have hh := add_lt_add_of_lt_of_le (mul_lt_mul_of_pos_left hp hl)
    (mul_le_mul_of_nonneg_left he (sub_nonneg.mpr hw.2))
  rw [rule, ← ha, ← hb]
  linarith

theorem integrated_at {k : ℕ} (hk : 1 < k) {μ c : ℝ} (hm : 0 < μ)
    (hc : μ < c) {σ A B D p : ℝ}
    (hq : ∀ y ∈ Set.Icc (0:ℝ) 1, σ*basicFunction k ((μ/c)^2) y ≤ A+B*y+D*y^2)
    (hs : ∀ y ∈ Set.Ioo (0:ℝ) 1, y ≠ p → σ*basicFunction k ((μ/c)^2) y < A+B*y+D*y^2)
    {y : ℝ} (hy : 0 < y) (hu : y ≤ 1) :
    σ*mixtureFunction k ((μ/c)^2) y < A+(B/3)*y+(D/5)*y^2 := by
  have hx := mul_pos hm (Real.sqrt_pos.mpr hy)
  have he := mul_le_of_le_one_right hm.le (Real.sqrt_le_one.mpr hu)
  have hi := integrated_strict hk hm hc hq hs hx he
  rwa [mul_pow, Real.sq_sqrt hy.le, mul_div_cancel_left₀ _ (by positivity)] at hi

theorem mixture_stricter {k : ℕ} (hk : 1 < k) {μ c : ℝ} (hm : 0 < μ)
    (hc : μ < c) {a b σ p e l q v w : ℝ}
    (hs : admissible a b σ p e l) (hn : σ ≠ 0)
    (ht : admissible (3*a) (5*b) σ q v w) (hq : 0 < q) (hw : 0 < w) :
    σ*rule q v w (mixtureFunction k ((μ/c)^2)) <
    σ*rule p e l (basicFunction k ((μ/c)^2)) := by
  have hc' := hm.trans hc
  have hf := basic_positive (show 0 < k by omega)
    (show 0 < (μ/c)^2 by positivity) (pow_lt_one₀ (by positivity)
    ((div_lt_one hc').mpr hc) (by decide))
  obtain ⟨A,B,D,hl,h,hb⟩ := strict_bound hf hs hn
  have h1 := integrated_at hk hm hc hl h hq ht.1.2
  have h2 : σ*mixtureFunction k ((μ/c)^2) v ≤ A+(B/3)*v+(D/5)*v^2 := by
    rcases ht.2.1.1.eq_or_lt with he | he
    · have h0 := hl 0 ⟨le_rfl, zero_le_one⟩
      rw [(origin_values hk _).1] at h0
      rw [← he, (origin_values hk _).2]
      simpa using h0
    exact (integrated_at hk hm hc hl h he ht.2.1.2).le
  have hh := compare_rules ht hw h1 h2
  linarith

theorem mixture_nested {k : ℕ} (hk : 1 < k) {μ c : ℝ} (hm : 0 < μ)
    (hc : μ < c) {a b : ℝ} (hf : interiorMoments a b)
    (hg : interiorMoments (3*a) (5*b)) :
    let F := basicFunction k ((μ/c)^2)
    let H := mixtureFunction k ((μ/c)^2)
    lowRule a b F < lowRule (3*a) (5*b) H ∧ highRule (3*a) (5*b) H < highRule a b F := by
  have ha := hg.1
  have hb : 0 < 5*b := (sq_nonneg _).trans_lt hg.2.2.1
  have ht : 0 < 1-3*a := sub_pos.mpr hg.2.1
  have he : 0 < 1-2*(3*a)+5*b := by nlinarith [hg.2.2.1, sq_nonneg (1-3*a)]
  have h1 := mixture_stricter hk hm hc (lower_valid hf) (by norm_num)
    (lower_valid hg) (div_pos hb ha) (div_pos (sq_pos_of_pos ha) hb)
  have h2 := mixture_stricter hk hm hc (upper_valid hf) one_ne_zero
    (upper_valid hg) (div_pos (sub_pos.mpr hg.2.2.2) ht) (div_pos (sq_pos_of_pos ht) he)
  dsimp only [lowRule,highRule]
  constructor <;> linarith

end PidOrder
