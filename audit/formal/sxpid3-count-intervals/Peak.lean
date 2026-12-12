import Inner

open Set Finset PIDRealTail
set_option autoImplicit false
namespace CountEnclosure

/-- Unique largest residual in units of the inner grid over the entire
    family. The actual precision schedule starts above zero. -/
theorem peak (b : ℕ) {x : ℝ} (hx : 0 ≤ x) (hc : x ≤ 1/3) :
    let a := (2:ℝ)^b * (2 * halfTail (N2.count b) x)
    a ≤ Real.log 2 - 2/3 ∧ (a = Real.log 2 - 2/3 ↔ b = 0 ∧ x = 1/3) := by
  have he : 2 * halfTail 1 (1/3:ℝ) = Real.log 2 - 2/3 := by
    norm_num [halfTail]
    ring
  have hlo : (2:ℝ)/81 < Real.log 2 - 2/3 := by
    rw [← he]
    have h := first_omitted 1 (x := 1/3) (by norm_num) (by norm_num)
    norm_num at h
    linarith
  by_cases hb : b = 0
  · have hs : StrictMonoOn (halfTail 1) (Icc (0:ℝ) (1/3)) := by
      have hd (t : ℝ) (ht : t ∈ Icc (0:ℝ) (1/3)) :
          HasDerivAt (halfTail 1) ((t^2)^1 / (1-t^2)) t :=
        Real.hasDerivAt_half_log_one_add_div_one_sub_sub_sum_range 1
          (by linarith [ht.1]) (by linarith [ht.2])
      apply strictMonoOn_of_hasDerivWithinAt_pos (convex_Icc 0 (1/3))
        (fun t ht => (hd t ht).continuousAt.continuousWithinAt)
        (fun t ht => (hd t (interior_subset ht)).hasDerivWithinAt)
      intro t ht
      simp only [interior_Icc, Set.mem_Ioo] at ht
      exact div_pos (pow_pos (pow_pos ht.1 _) _) (by nlinarith [ht.1, ht.2])
    subst b
    change 2^0 * (2 * halfTail 1 x) ≤ _ ∧ (2^0 * (2 * halfTail 1 x) = _ ↔ 0 = (0:ℕ) ∧ x = 1/3)
    rw [pow_zero, one_mul, ← he]
    rcases hc.eq_or_lt with heq | hlt
    · simp [heq]
    have hg := hs (show x ∈ Icc (0:ℝ) (1/3) from ⟨hx,hc⟩)
      (by exact right_mem_Icc.mpr (by norm_num)) hlt
    exact ⟨by linarith, iff_of_false (by linarith) (fun h => hlt.ne h.2)⟩
  have bound : (2:ℝ)^b * (2 * halfTail (N2.count b) x) ≤ 1/60 := by
    have hc' : 2 ≤ N2.count b := by unfold N2.count N2.up; omega
    have hn : (5:ℝ) ≤ 2*(N2.count b:ℝ)+1 := by exact_mod_cast (show 5 ≤ 2*N2.count b+1 by omega)
    have hd : (8:ℝ)/9 ≤ 1-x^2 := by nlinarith
    have hprod := mul_le_mul hn hd (by norm_num) (by linarith)
    rw [← mul_assoc]
    refine (mul_le_mul_of_nonneg_left (sharp (N2.count b) hx (by linarith)).2.1
      (show (0:ℝ) ≤ 2^b*2 by positivity)).trans ?_
    unfold upper
    rw [← mul_div_assoc, div_le_iff₀ (by linarith)]
    linarith [scheduled_power b hx hc]
  exact ⟨by linarith, iff_of_false (by linarith) (fun h => hb h.1)⟩

end CountEnclosure
