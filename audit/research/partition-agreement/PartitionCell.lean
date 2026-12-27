import PartitionModel

set_option autoImplicit false
open Real Finset

namespace PartitionAgreement

noncomputable def credit (a b c : ℝ) : ℝ :=
  if c = 0 then 0 else max 0 (log 4 - cost a b c)

theorem log_four_pos : 0 < log 4 := log_pos (by norm_num)

theorem credit_nonneg (a b c : ℝ) : 0 ≤ credit a b c := by
  unfold credit
  split
  · exact le_rfl
  · exact le_max_left _ _

theorem credit_swap (a b c : ℝ) : credit a b c = credit b a c := by
  simp only [credit, cost, add_comm a b, mul_comm a b]

theorem smaller {a b c : ℝ} (hc : 0 ≤ c) (hb : c ≤ b) (ha : c < a) :
    credit a b c ≤ -log (1 - c / a) := by
  have ap : 0 < a := hc.trans_lt ha
  have pos : 0 < 1 - c / a := sub_pos.mpr ((div_lt_one ap).mpr ha)
  have low : 0 ≤ -log (1 - c / a) :=
    neg_nonneg.mpr (log_nonpos pos.le (sub_le_self _ (div_nonneg hc ap.le)))
  by_cases z : c = 0
  · simpa only [credit, z, ↓reduceIte] using low
  have bp : 0 < b := (lt_of_le_of_ne hc (Ne.symm z)).trans_le hb
  simp only [credit, cost, z, ↓reduceIte]
  refine max_le low ?_
  have h : 4 * (1 - c / a) ≤ (a + b - c)^2 / (a * b) := by
    field_simp
    nlinarith [sq_nonneg (a - b - c)]
  have l := log_le_log (mul_pos (by norm_num : (0 : ℝ) < 4) pos) h
  rw [log_mul (by norm_num) pos.ne'] at l
  linarith

theorem larger {a b c : ℝ} (ap : 0 < a) (hb : c ≤ b) (ha : a ≤ 2*c) :
    credit a b c ≤ log 4 + log (c/a) := by
  have cp : 0 < c := by linarith
  have bp : 0 < b := cp.trans_le hb
  have pos := div_pos cp ap
  have low : 0 ≤ log 4 + log (c/a) := by
    rw [← log_mul (by norm_num) pos.ne']
    apply log_nonneg
    field_simp
    linarith
  simp only [credit, cost, cp.ne', ↓reduceIte]
  refine max_le low ?_
  have h : (c/a)⁻¹ ≤ (a + b - c)^2 / (a*b) := by
    rw [inv_div]
    have k := mul_nonneg (sub_nonneg.mpr hb)
      (add_nonneg (mul_nonneg cp.le (sub_nonneg.mpr hb))
        (mul_nonneg ap.le (sub_nonneg.mpr ha)))
    field_simp
    nlinarith only [k]
  have l := log_le_log (inv_pos.mpr pos) h
  rw [log_inv] at l
  linarith

theorem small_share {x : ℝ} (h : 0 ≤ x) (u : x ≤ 1/2) :
    -log (1 - x) ≤ log 4 * x := by
  have k := strictConcaveOn_log_Ioi.concaveOn.2
    (show (1:ℝ) ∈ Set.Ioi 0 by norm_num)
    (show (2:ℝ)⁻¹ ∈ Set.Ioi 0 by norm_num)
    (show 0 ≤ 1 - 2*x by linarith) (show 0 ≤ 2*x by positivity)
    (by ring)
  simp only [smul_eq_mul, log_one, log_inv] at k
  rw [show (1 - 2*x)*1 + 2*x*(2:ℝ)⁻¹ = 1-x by ring] at k
  rw [show (4:ℝ) = 2*2 by norm_num, log_mul (by norm_num) (by norm_num)]
  linarith

end PartitionAgreement
