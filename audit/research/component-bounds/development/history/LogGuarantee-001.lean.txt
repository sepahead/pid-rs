import RangeReduction

/- Guarantees concern the arithmetic midpoint of an outward interval.
   The last four tests are failures of that width certificate. -/
set_option autoImplicit false
open Finset
noncomputable section

namespace PidOrder

theorem scale_exists {R : ℝ} (hR : 1 ≤ R) :
    ∃ (e : ℕ) (h : ℝ), 1 ≤ h ∧ h < 2 ∧ R = 2^e*h := by
  obtain ⟨e,hl,hr⟩ := exists_nat_pow_near hR (show (1:ℝ) < 2 by norm_num)
  rw [pow_succ, mul_comm] at hr
  have he : 0 < (2:ℝ)^e := by positivity
  exact ⟨e, R/2^e, (one_le_div he).mpr hl, (div_lt_iff₀ he).mpr hr,
    (mul_div_cancel₀ _ he.ne').symm⟩

theorem percent_guarantee {θ L W : ℝ} (h : logBand 2 θ L W) (hp : 0 < θ) :
    |(L+(L+W))/2-θ|/θ ≤ 1/100 :=
  (log_relative h hp).trans (by norm_num [widthBudget])

theorem ppm_guarantee {θ L W : ℝ} (h : logBand 5 θ L W) (hp : 0 < θ) :
    |(L+(L+W))/2-θ|/θ ≤ 4/1000000 :=
  (log_relative h hp).trans (by norm_num [widthBudget])

theorem general_guarantee {R : ℝ} (hR : 1 < R) :
    ∃ (e : ℕ) (h : ℝ), 1 ≤ h ∧ h < 2 ∧ R = 2^e*h ∧
    (let L := logStart 2 e h
     let W := logWidth 2 e h
     |(L+(L+W))/2-Real.log R|/Real.log R ≤ 1/100) ∧
    (let L := logStart 5 e h
     let W := logWidth 5 e h
     |(L+(L+W))/2-Real.log R|/Real.log R ≤ 4/1000000) := by
  obtain ⟨e,h,hl,hu,he⟩ := scale_exists hR.le
  have hp := Real.log_pos hR
  refine ⟨e,h,hl,hu,he,?_⟩
  rw [he] at hp ⊢
  exact ⟨percent_guarantee (log_interval (by decide) e hl hu.le) hp,
    ppm_guarantee (log_interval (by decide) e hl hu.le) hp⟩

def certificateAtTwo (n : ℕ) : ℝ :=
  logWidth n 1 1 / (2*logStart n 1 1)

theorem one_term : 1/100 < certificateAtTwo 1 := by
  norm_num [certificateAtTwo, logWidth, logStart, oddCap, halfOdd, logOffset, sum_range_succ]

theorem two_terms : 4/1000000 < certificateAtTwo 2 := by
  norm_num [certificateAtTwo, logWidth, logStart, oddCap, halfOdd, logOffset, sum_range_succ]

theorem three_terms : 4/1000000 < certificateAtTwo 3 := by
  norm_num [certificateAtTwo, logWidth, logStart, oddCap, halfOdd, logOffset, sum_range_succ]

theorem four_terms : 4/1000000 < certificateAtTwo 4 := by
  norm_num [certificateAtTwo, logWidth, logStart, oddCap, halfOdd, logOffset, sum_range_succ]

end PidOrder
