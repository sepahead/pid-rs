import Switch

/- A unique change of order for fixed shape. No claim that the
   corresponding real threshold is rational. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem rate_deriv (n : ℕ) {d : ℝ} (hd : 0 ≤ d) :
    HasDerivAt (rate (n+1))
      ((((1+2*d)^(n+2)) + 1 - n*2*d) / ((1+2*d)^(n+2))) d := by
  have ht : 0 < 1+2*d := by linarith
  have h := ((((hasDerivAt_id' d).const_mul 2).const_add 1).fun_inv ht.ne').fun_pow (n+1)
  unfold rate
  convert (hasDerivAt_id' d).mul (h.const_add 1) using 1
  simp only [Nat.cast_add, Nat.cast_one, Nat.add_sub_cancel, inv_pow, pow_succ]
  field_simp
  ring

theorem rate_strict (n : ℕ) : StrictMonoOn (rate (n+1)) (Set.Ici 0) := by
  apply strictMonoOn_of_deriv_pos (convex_Ici 0)
  · exact fun _ hx => (rate_deriv n hx).continuousAt.continuousWithinAt
  · intro x hx
    have h : 0 ≤ x := interior_subset hx
    have hi := one_add_mul_le_pow (show (-2 : ℝ) ≤ 2*x by linarith) (n+2)
    rw [(rate_deriv n h).deriv]
    apply div_pos _ (pow_pos (by linarith) _)
    push_cast at hi
    linarith

theorem steps_anti (n : ℕ) : AntitoneOn (steps n) (Set.Ici 0) := by
  intro x hx y _ h
  have h0 : 0 ≤ x := hx
  have h1 := h0.trans h
  refine sum_le_sum fun i _ => ?_
  exact pow_le_pow_left₀ (by positivity : 0 ≤ (1+y)⁻¹)
    (inv_anti₀ (by linarith : 0 < 1+x) (by linarith : 1+x ≤ 1+y)) _

theorem comparison_strict (k : ℕ) {c : ℝ} (hc : 0 < c) :
    StrictMonoOn (comparison k c) (Set.Ici 0) := by
  intro x hx y hy h
  unfold comparison
  have hl := mul_lt_mul_of_pos_left (rate_strict (k+3) hx hy h) hc
  change c * rate (k+4) x < c * rate (k+4) y at hl
  linarith [steps_anti (k+2) hx hy h.le]

theorem comparison_zero (k : ℕ) (c : ℝ) : comparison k c 0 < 0 := by
  simp [comparison, rate, steps]
  linarith

theorem comparison_continuous (k : ℕ) (c : ℝ) :
    ContinuousOn (comparison k c) (Set.Ici 0) := by
  intro x hx
  have hd : 0 ≤ x := hx
  have hh : ContinuousAt (fun z : ℝ => (1+z)⁻¹) x :=
    (continuousAt_const.add continuousAt_id).inv₀ (by dsimp; linarith)
  have hs : ∀ n : ℕ, ContinuousAt (steps n) x := by
    intro n
    induction n with
    | zero => rw [show steps 0 = fun _ => 0 by ext z; simp [steps]]; exact continuousAt_const
    | succ n ih =>
      have he : steps (n+1) = fun z => steps n z + ((1+z)⁻¹)^(n+1) := by
        ext z
        simp [steps, sum_range_succ]
      rw [he]
      exact ih.add (hh.pow _)
  exact (ContinuousAt.sub ((rate_deriv (k+3) hd).continuousAt.const_mul c) (hs (k+2))).continuousWithinAt

theorem comparison_positive (k : ℕ) {c d : ℝ} (hc : 0 < c) (hd : 0 ≤ d)
    (hb : k+2 < c*d) : 0 < comparison k c d := by
  have hs : steps (k+2) d ≤ steps (k+2) 0 :=
    steps_anti (k+2) (show (0:ℝ) ∈ Set.Ici 0 from Set.mem_Ici.mpr le_rfl) hd hd
  have he : steps (k+2) 0 = k + (2 : ℝ) := by simp [steps]
  rw [he] at hs
  have hr : d ≤ rate (k+4) d := by
    unfold rate
    exact le_mul_of_one_le_right hd (le_add_of_nonneg_right (by positivity))
  exact sub_pos.mpr (hs.trans_lt (hb.trans_le (mul_le_mul_of_nonneg_left hr hc.le)))

theorem unique_threshold (k : ℕ) {c : ℝ} (hc : 0 < c) :
    ∃! d : ℝ, 0 < d ∧ comparison k c d = 0 := by
  let b : ℝ := (k+3:ℝ)/c
  have hb : 0 < b := by unfold b; positivity
  have hu : 0 < comparison k c b := by
    apply comparison_positive k hc hb.le
    rw [show c*b = k+3 by unfold b; field_simp]
    linarith
  obtain ⟨d, hd, he⟩ := intermediate_value_Icc hb.le
    ((comparison_continuous k c).mono Set.Icc_subset_Ici_self)
    (show (0 : ℝ) ∈ Set.Icc (comparison k c 0) (comparison k c b) from
      ⟨(comparison_zero k c).le, hu.le⟩)
  have hd0 : 0 < d := lt_of_le_of_ne hd.1 (fun h => (comparison_zero k c).ne (h.symm ▸ he))
  refine ⟨d, ⟨hd0, he⟩, ?_⟩
  rintro x ⟨hx, hx'⟩
  exact (comparison_strict k hc).injOn hx.le hd0.le (hx'.trans he.symm)

theorem threshold_sides (k : ℕ) {c d x : ℝ} (hc : 0 < c) (hd : 0 < d)
    (h : comparison k c d = 0) (hx : 0 < x) :
    (x < d → comparison k c x < 0) ∧ (d < x → 0 < comparison k c x) :=
  ⟨fun hlt => (comparison_strict k hc hx.le hd.le hlt).trans_eq h,
   fun hlt => h.symm.trans_lt (comparison_strict k hc hd.le hx.le hlt)⟩

end PidOrder
