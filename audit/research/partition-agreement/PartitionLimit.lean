import PartitionProof

set_option autoImplicit false
open Real Finset

namespace PartitionAgreement

theorem limit :
    let p : Unit → Bool → ℝ := fun _ _ => 1/2
    (∀ i j, 0 ≤ p i j) ∧ (∑ i, ∑ j, p i j) = 1 ∧
    ∀ K : ℝ, log 4 < K → ∀ σ : Equiv.Perm (Unit ⊕ Bool),
      means p < K * (1 - kept p σ) := by
  let p : Unit → Bool → ℝ := fun _ _ => 1/2
  refine ⟨?_, ?_, ?_⟩
  · intro i j
    norm_num
  · norm_num [Fintype.sum_bool]
  · intro K hK σ
    have g : 0 < K := log_four_pos.trans hK
    have m : kept p σ ≤ 1/2 := by
      simp only [kept, p, Fintype.sum_unique, Fintype.sum_bool]
      cases σ (Sum.inl ()) with
      | inl i => norm_num
      | inr j => cases j <;> norm_num
    have d : means p = log 2 := by
      norm_num [means, p, Fintype.sum_bool, cost]
      ring
    have h : log 4 = log 2 + log 2 := by
      rw [← log_mul (by norm_num) (by norm_num)]
      norm_num
    change means p < K * (1 - kept p σ)
    rw [d]
    nlinarith [mul_le_mul_of_nonneg_left m g.le]

theorem unnormalised :
    let p : Unit → Unit → ℝ := fun _ _ => 0
    (∀ i j, 0 ≤ p i j) ∧ ∀ σ : Equiv.Perm (Unit ⊕ Unit),
      means p < log 4 * (1 - kept p σ) := by
  simp [means, kept, log_four_pos]

end PartitionAgreement
