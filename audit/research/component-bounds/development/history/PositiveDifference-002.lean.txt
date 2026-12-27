import SmallWidth

/- The positive reciprocal factor makes the third remainder
   strictly positive away from the three interpolation arguments. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

def positiveDifferences : ℕ → (ℝ → ℝ) → Prop
  | 0, f => ∀ x ∈ Set.Icc (0:ℝ) 1, 0 < f x
  | n+1, f => ∀ p ∈ Set.Icc (0:ℝ) 1, ∃ g, positiveDifferences n g ∧
      ∀ x ∈ Set.Icc (0:ℝ) 1, f x = f p + (x-p)*g x

theorem positive_inverse_product {n : ℕ} {t : ℝ} (ht : 0 < t) (ht' : t < 1)
    {f : ℝ → ℝ} (h : differences n f) (hp : ∀ x ∈ Set.Icc (0:ℝ) 1, 0 < f x) :
    positiveDifferences n (fun x => f x * (1-t*x)⁻¹) := by
  induction n generalizing f with
  | zero =>
    exact fun x hx => mul_pos (hp x hx) (inv_pos.mpr (pole_positive ht.le ht' hx))
  | succ n ih =>
    intro p he
    obtain ⟨g,hg,hf⟩ := h.2 p he
    have hu := pole_positive ht.le ht' he
    have hc : 0 < t*f p*(1-t*p)⁻¹ := mul_pos (mul_pos ht (hp p he)) (inv_pos.mpr hu)
    refine ⟨_, ih (differences_add hg (differences_const n hc.le))
      (fun x hx => add_pos_of_nonneg_of_pos (differences_nonneg hg x hx) hc), ?_⟩
    intro x hx
    dsimp only
    rw [hf x hx]
    have hv := pole_positive ht.le ht' hx
    generalize h1 : 1-t*p = A at *
    generalize h2 : 1-t*x = B at *
    field_simp
    rw [← h1, ← h2]
    ring

theorem basic_positive {k : ℕ} (hk : 0 < k) {t : ℝ} (ht : 0 < t) (ht' : t < 1) :
    positiveDifferences 3 (basicFunction k t) := by
  cases k with
  | zero => omega
  | succ n =>
    have he := (evenOdd_differences (n+1) ht.le).1
    have hp : ∀ x ∈ Set.Icc (0:ℝ) 1, 0 < (evenOdd (n+1) (t*x)).1 := by
      obtain ⟨j,hj,h⟩ := he.2 0 ⟨le_rfl, zero_le_one⟩
      intro x hx
      have hh := h x hx
      simp only [mul_zero, at_origin, sub_zero] at hh
      linarith [mul_nonneg hx.1 (differences_nonneg hj x hx)]
    have hb := differences_pow (differences_inverse 3 ht.le ht') n
    have hi := positive_inverse_product ht ht' (differences_mul he hb)
      (fun x hx => mul_pos (hp x hx) (pow_pos (inv_pos.mpr (pole_positive ht.le ht' hx)) n))
    unfold basicFunction
    simp only [pow_succ, ← mul_assoc]
    exact hi

theorem interpolate_strict {f : ℝ → ℝ} (hf : positiveDifferences 3 f)
    {p e : ℝ} (hp : p ∈ Set.Icc (0:ℝ) 1) (he : e ∈ Set.Icc (0:ℝ) 1) :
    ∃ (A B D : ℝ) (j : ℝ → ℝ), (∀ x ∈ Set.Icc (0:ℝ) 1, 0 < j x) ∧
      ∀ x ∈ Set.Icc (0:ℝ) 1, f x = A+B*x+D*x^2+(x-p)^2*(x-e)*j x := by
  obtain ⟨g, hg, a⟩ := hf p hp
  obtain ⟨h, hh, b⟩ := hg p hp
  obtain ⟨j, hj, d⟩ := hh e he
  refine ⟨f p-p*g p+p^2*h e, g p-2*p*h e, h e, j, hj, ?_⟩
  intro x hx
  rw [a x hx, b x hx, d x hx]
  ring

theorem strict_bound {f : ℝ → ℝ} (hf : positiveDifferences 3 f)
    {a b σ p e l : ℝ} (hr : admissible a b σ p e l) (hn : σ ≠ 0) :
    ∃ A B D : ℝ, (∀ x ∈ Set.Icc (0:ℝ) 1, σ*f x ≤ A+B*x+D*x^2) ∧
      (∀ x ∈ Set.Ioo (0:ℝ) 1, x ≠ p → σ*f x < A+B*x+D*x^2) ∧
      A+B*a+D*b = σ*rule p e l f := by
  obtain ⟨hp, he, _, ha, hb, hs⟩ := hr
  obtain ⟨A,B,D,j,hj,h⟩ := interpolate_strict hf hp he
  refine ⟨σ*A, σ*B, σ*D, ?_, ?_, ?_⟩
  · intro x hx
    rw [h x hx]
    have hh := mul_nonpos_of_nonpos_of_nonneg (hs x hx)
      (mul_nonneg (sq_nonneg (x-p)) (hj x hx).le)
    linarith
  · intro x hx hne
    have ht := Set.Ioo_subset_Icc_self hx
    have hl : σ*(x-e) < 0 := by
      rcases lt_or_gt_of_ne hn with hn' | hn'
      · have ho := hs 0 ⟨le_rfl, zero_le_one⟩
        nlinarith [hx.1]
      · have ho := hs 1 ⟨zero_le_one, le_rfl⟩
        nlinarith [hx.2]
    have hh := mul_neg_of_neg_of_pos hl
      (mul_pos (sq_pos_of_ne_zero (sub_ne_zero.mpr hne)) (hj x ht))
    rw [h x ht]
    linarith
  · rw [rule, h p hp, h e he, ← ha, ← hb]
    ring

end PidOrder
