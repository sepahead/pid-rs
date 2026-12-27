import PositiveDifference

/- One strict derivative inequality at an interior point suffices
   when all the remaining derivative inequalities are weak. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

theorem derivative_strict {a b : ℝ} (hab : a ≤ b) {f g f' g' : ℝ → ℝ}
    (hf : ∀ x ∈ Set.Icc a b, HasDerivAt f (f' x) x)
    (hg : ∀ x ∈ Set.Icc a b, HasDerivAt g (g' x) x)
    (h : ∀ x ∈ Set.Icc a b, f' x ≤ g' x)
    (hs : ∃ x ∈ Set.Ioo a b, f' x < g' x) : f b - f a < g b - g a := by
  obtain ⟨x,hx,ht⟩ := hs
  have he := Set.Ioo_subset_Icc_self hx
  refine lt_of_le_of_ne (derivative_order hab hf hg h) ?_
  intro hn
  have hc : (fun y => g y - f y) =ᶠ[nhds x] (fun _ => g a - f a) := by
    refine (Filter.eventually_mem_set.mpr (Icc_mem_nhds hx.1 hx.2)).mono ?_
    intro y hy
    have hl := derivative_order hy.1 (f' := f') (g' := g')
      (fun z hz => hf z ⟨hz.1, hz.2.trans hy.2⟩)
      (fun z hz => hg z ⟨hz.1, hz.2.trans hy.2⟩)
      (fun z hz => h z ⟨hz.1, hz.2.trans hy.2⟩)
    have hr := derivative_order hy.2 (f' := f') (g' := g')
      (fun z hz => hf z ⟨hy.1.trans hz.1, hz.2⟩)
      (fun z hz => hg z ⟨hy.1.trans hz.1, hz.2⟩)
      (fun z hz => h z ⟨hy.1.trans hz.1, hz.2⟩)
    change g y - f y = g a - f a
    linarith
  have hd := ((hg x he).fun_sub (hf x he)).unique
    ((hasDerivAt_const x (g a - f a)).congr_of_eventuallyEq hc)
  linarith

theorem interior_offset {μ x : ℝ} (hx : 0 < x) (h : x ≤ μ) (p : ℝ) :
    ∃ z ∈ Set.Ioo (0:ℝ) x, z^2/μ^2 ≠ p := by
  by_cases he : (x/2)^2/μ^2 = p
  · refine ⟨x/3, ⟨by linarith, by linarith⟩, ?_⟩
    rw [← he]
    exact (div_lt_div_of_pos_right (by nlinarith) (sq_pos_of_pos (hx.trans_le h))).ne
  exact ⟨x/2, ⟨by linarith, by linarith⟩, he⟩

theorem primitive_strict_scale (A B D K x μ : ℝ) :
    x*K*(A+(B/3)*(x^2/μ^2)+(D/5)*(x^2/μ^2)^2) =
    primitive (K*A) (2*K*B/μ^2) (24*K*D/μ^4) 0 0 x := by
  simp only [primitive, div_eq_mul_inv, ← inv_pow]
  ring

theorem paired_primitive {k : ℕ} (hk : 0 < k) {c z : ℝ} (hz : 0 ≤ z) (hc : z < c) (σ : ℝ) :
    HasDerivAt (fun x => σ*offsetSlope (k-1) c x) (σ*paired k c z) z := by
  have hd := (offsetSlope_deriv (k-1) hz hc).const_mul σ
  rwa [show k-1+1 = k by omega] at hd

theorem integrated_strict {k : ℕ} (hk : 1 < k) {μ c : ℝ} (hm : 0 < μ)
    (hc : μ < c) {σ A B D p : ℝ}
    (hq : ∀ y ∈ Set.Icc (0:ℝ) 1, σ*basicFunction k ((μ/c)^2) y ≤ A+B*y+D*y^2)
    (hs : ∀ y ∈ Set.Ioo (0:ℝ) 1, y ≠ p → σ*basicFunction k ((μ/c)^2) y < A+B*y+D*y^2)
    {x : ℝ} (hx : 0 < x) (hu : x ≤ μ) :
    σ*mixtureFunction k ((μ/c)^2) (x^2/μ^2) <
      A+(B/3)*(x^2/μ^2)+(D/5)*(x^2/μ^2)^2 := by
  have h0 : 0 < k := by omega
  let K := kernel k c
  have hK : 0 < K := kernel_positive h0 (hm.trans hc)
  have he : ∀ z ∈ Set.Icc 0 x, σ*paired k c z ≤
      majorant (K*A) (2*K*B/μ^2) (24*K*D/μ^4) 0 0 z := by
    intro z hz
    have hl : -μ ≤ z := by linarith [hz.1]
    have hr := hz.2.trans hu
    have hb := mul_le_mul_of_nonneg_left (hq _ (normalized_interval hm hl hr)) hK.le
    rw [mul_left_comm, quadratic_scale] at hb
    rw [basic_identity h0 hm hc hl hr]
    simpa [majorant] using hb
  have ht : ∃ z ∈ Set.Ioo 0 x, σ*paired k c z <
      majorant (K*A) (2*K*B/μ^2) (24*K*D/μ^4) 0 0 z := by
    obtain ⟨z,hz,hne⟩ := interior_offset hx hu p
    have hl : -μ ≤ z := by linarith [hz.1]
    have hr := hz.2.trans_le hu
    have hm' : z^2/μ^2 ∈ Set.Ioo (0:ℝ) 1 :=
      ⟨div_pos (sq_pos_of_pos hz.1) (sq_pos_of_pos hm),
       (div_lt_one (sq_pos_of_pos hm)).mpr (by nlinarith [hz.1])⟩
    have hb := mul_lt_mul_of_pos_left (hs _ hm' hne) hK
    rw [mul_left_comm, quadratic_scale] at hb
    refine ⟨z,hz,?_⟩
    rw [basic_identity h0 hm hc hl hr.le]
    simpa [majorant] using hb
  have hi := derivative_strict hx.le (f' := fun z => σ*paired k c z)
    (g' := majorant (K*A) (2*K*B/μ^2) (24*K*D/μ^4) 0 0)
    (fun z hz => paired_primitive h0 hz.1 (hz.2.trans_lt (hu.trans_lt hc)) σ)
    (fun z _ => primitive_deriv _ _ _ _ _ z) he ht
  have ho : offsetSlope (k-1) c 0 = 0 := by simp [offsetSlope]
  have hv : primitive (K*A) (2*K*B/μ^2) (24*K*D/μ^4) 0 0 0 = 0 := by simp [primitive]
  rw [ho, mul_zero, sub_zero, hv, sub_zero, ← primitive_strict_scale,
    primitive_identity (show 0 < k-1 by omega) hm hc (by linarith) hu,
    show k-1+1 = k by omega, mul_left_comm] at hi
  exact lt_of_mul_lt_mul_left hi (mul_pos hx hK).le

end PidOrder
