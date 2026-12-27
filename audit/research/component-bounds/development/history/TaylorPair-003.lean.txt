import Moment

/- Compare paired offsets by integrating a derivative inequality
   twice. Either sign of the desired inequality can be used. -/
set_option autoImplicit false
noncomputable section

namespace PidOrder

theorem derivative_order {a b : ℝ} (hab : a ≤ b) {f g f' g' : ℝ → ℝ}
    (hf : ∀ x ∈ Set.Icc a b, HasDerivAt f (f' x) x)
    (hg : ∀ x ∈ Set.Icc a b, HasDerivAt g (g' x) x)
    (h : ∀ x ∈ Set.Icc a b, f' x ≤ g' x) : f b - f a ≤ g b - g a := by
  have hd : ∀ x ∈ Set.Icc a b, HasDerivAt (fun z => g z - f z) (g' x - f' x) x :=
    fun x hx => (hg x hx).fun_sub (hf x hx)
  have he : MonotoneOn (fun z => g z - f z) (Set.Icc a b) := by
    refine monotoneOn_of_deriv_nonneg (convex_Icc a b)
      (fun x hx => (hd x hx).continuousAt.continuousWithinAt)
      (fun x hx => (hd x (interior_subset hx)).differentiableAt.differentiableWithinAt) ?_
    intro x hx
    rw [(hd x (interior_subset hx)).deriv]
    exact sub_nonneg.mpr (h x (interior_subset hx))
  linarith [show g a - f a ≤ g b - f b from he ⟨le_rfl, hab⟩ ⟨hab, le_rfl⟩ hab]

def paired (k : ℕ) (c x : ℝ) : ℝ :=
  (kernel k (c-x) + kernel k (c+x))/2

def offsetSlope (k : ℕ) (c x : ℝ) : ℝ :=
  (kernel k (c-x) - kernel k (c+x))/2

theorem paired_deriv (k : ℕ) {c x : ℝ} (hx : 0 ≤ x) (h : x < c) :
    HasDerivAt (paired k c) (offsetSlope (k+1) c x) x := by
  have hl := (kernel_slope k (sub_pos.mpr h)).comp x ((hasDerivAt_id' x).const_sub c)
  have hr := (kernel_slope k (show 0 < c+x by linarith)).comp x
    ((hasDerivAt_id' x).const_add c)
  unfold paired
  simpa [offsetSlope, Function.comp_def, sub_eq_add_neg] using
    (hl.fun_add hr).div_const 2

theorem offsetSlope_deriv (k : ℕ) {c x : ℝ} (hx : 0 ≤ x) (h : x < c) :
    HasDerivAt (offsetSlope k c) (paired (k+1) c x) x := by
  have hl := (kernel_slope k (sub_pos.mpr h)).comp x ((hasDerivAt_id' x).const_sub c)
  have hr := (kernel_slope k (show 0 < c+x by linarith)).comp x
    ((hasDerivAt_id' x).const_add c)
  unfold offsetSlope
  simpa [paired, Function.comp_def] using
    (hl.fun_sub hr).div_const 2

theorem paired_mono (k : ℕ) {c a b : ℝ} (ha : 0 ≤ a) (hab : a ≤ b) (hb : b < c) :
    paired k c a ≤ paired k c b := by
  have h := derivative_order hab (f := fun _ => 0) (f' := fun _ => 0)
    (g := paired k c) (g' := offsetSlope (k+1) c) (fun x _ => hasDerivAt_const x 0)
    (fun x hx => paired_deriv k (ha.trans hx.1) (hx.2.trans_lt hb))
    (fun x hx => div_nonneg (sub_nonneg.mpr (kernel_decreasing (Nat.succ_pos k)
      (show 0 < c-x by linarith [hx.2]) (by linarith [hx.1]))) (by norm_num))
  linarith

theorem paired_zero (k : ℕ) (c : ℝ) : paired k c 0 = kernel k c := by
  simp [paired]

theorem twice_derivative (k : ℕ) {c μ σ b d : ℝ} (hc : μ < c)
    (hq : ∀ x ∈ Set.Icc 0 μ, σ*paired (k+2) c x ≤ b + d*x^2/2)
    {x : ℝ} (hx : -μ ≤ x) (hy : x ≤ μ) :
    σ*paired k c x ≤ σ*kernel k c + b*x^2/2 + d*x^4/24 := by
  have step : ∀ y ∈ Set.Icc 0 μ, σ*offsetSlope (k+1) c y ≤ b*y + d*y^3/6 := by
    intro y h
    have hg : ∀ z ∈ Set.Icc 0 y, HasDerivAt (fun t => b*t + d*t^3/6)
        (b + d*z^2/2) z := by
      intro z _
      convert ((hasDerivAt_id' z).const_mul b).fun_add
        ((((hasDerivAt_id' z).fun_pow 3).const_mul d).div_const 6) using 1
      norm_num
      ring
    have he := derivative_order h.1 (f := fun t => σ*offsetSlope (k+1) c t)
      (f' := fun t => σ*paired (k+2) c t) (g' := fun t => b+d*t^2/2)
      (fun z hz => (offsetSlope_deriv (k+1) hz.1 (hz.2.trans_lt (h.2.trans_lt hc))).const_mul σ)
      hg (fun z hz => hq z ⟨hz.1, hz.2.trans h.2⟩)
    simpa [offsetSlope] using he
  have step' : ∀ y ∈ Set.Icc 0 μ, σ*paired k c y ≤ σ*kernel k c + b*y^2/2 + d*y^4/24 := by
    intro y h
    have hg : ∀ z ∈ Set.Icc 0 y, HasDerivAt (fun t => b*t^2/2 + d*t^4/24)
        (b*z + d*z^3/6) z := by
      intro z _
      convert ((((hasDerivAt_id' z).fun_pow 2).const_mul b).div_const 2).fun_add
        ((((hasDerivAt_id' z).fun_pow 4).const_mul d).div_const 24) using 1
      norm_num
      ring
    have he := derivative_order h.1 (f := fun t => σ*paired k c t)
      (f' := fun t => σ*offsetSlope (k+1) c t) (g' := fun t => b*t+d*t^3/6)
      (fun z hz => (paired_deriv k hz.1 (hz.2.trans_lt (h.2.trans_lt hc))).const_mul σ)
      hg (fun z hz => step z ⟨hz.1, hz.2.trans h.2⟩)
    rw [paired_zero] at he
    linarith
  rcases le_total 0 x with hp | hn
  · exact step' x ⟨hp, hy⟩
  have he := step' (-x) ⟨by linarith, by linarith⟩
  rw [show paired k c (-x) = paired k c x by simp [paired, sub_eq_add_neg, add_comm]] at he
  linarith

end PidOrder
