import PartitionLine
import PartitionMatching

set_option autoImplicit false
open Real Finset

namespace PartitionAgreement

theorem weighted (a b c : ℝ) (hc : 0 ≤ c) :
    log 4 * (c - c * (credit a b c / log 4)) ≤ c * cost a b c := by
  by_cases z : c = 0
  · simp [z]
  have h : log 4 - cost a b c ≤ credit a b c := by
    simp only [credit, z, ↓reduceIte]
    exact le_max_right _ _
  have g : log 4 * (c - c * (credit a b c / log 4)) =
      c * (log 4 - credit a b c) := by
    have := log_four_pos
    field_simp
  rw [g]
  exact mul_le_mul_of_nonneg_left (by linarith) hc

theorem bound : Bound := by
  intro I J _ _ _ _ p hp one
  let a := fun i => ∑ j, p i j
  let b := fun j => ∑ i, p i j
  let x := fun i j => credit (a i) (b j) (p i j) / log 4
  have x0 (i j) : 0 ≤ x i j := div_nonneg (credit_nonneg _ _ _) log_four_pos.le
  have row (i) : ∑ j, x i j ≤ 1 := by
    unfold x
    rw [← sum_div, div_le_one log_four_pos]
    apply line b (p i) (hp i)
    intro j
    exact single_le_sum (f := fun k => p k j) (fun k _ => hp k j) (mem_univ i)
  have col (j) : ∑ i, x i j ≤ 1 := by
    unfold x
    rw [← sum_div, div_le_one log_four_pos]
    simp_rw [credit_swap _ (b j)]
    apply line a (fun i => p i j) (fun i => hp i j)
    intro i
    exact single_le_sum (f := p i) (fun k _ => hp i k) (mem_univ j)
  obtain ⟨σ,hs⟩ := matching p x0 row col
  refine ⟨σ, ?_⟩
  calc
    _ ≤ log 4 * (1 - ∑ i, ∑ j, p i j * x i j) :=
      mul_le_mul_of_nonneg_left (sub_le_sub_left hs _) log_four_pos.le
    _ = ∑ i, ∑ j, log 4 * (p i j - p i j * x i j) := by
      simp only [← Finset.mul_sum, Finset.sum_sub_distrib, one]
    _ ≤ means p := by
      exact sum_le_sum (fun i _ => sum_le_sum (fun j _ =>
        weighted (a i) (b j) (p i j) (hp i j)))

end PartitionAgreement
