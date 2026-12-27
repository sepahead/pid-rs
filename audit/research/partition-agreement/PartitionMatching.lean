import PartitionModel

set_option autoImplicit false
open Finset Matrix

namespace PartitionAgreement

variable {I J : Type} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]

noncomputable def fill (x : I → J → ℝ) : Matrix (I ⊕ J) (I ⊕ J) ℝ
  | .inl i, .inl k => if i = k then 1 - ∑ j, x i j else 0
  | .inl i, .inr j => x i j
  | .inr j, .inl i => x i j
  | .inr j, .inr k => if j = k then 1 - ∑ i, x i j else 0

theorem filled {x : I → J → ℝ} (nonneg : ∀ i j, 0 ≤ x i j)
    (row : ∀ i, ∑ j, x i j ≤ 1) (col : ∀ j, ∑ i, x i j ≤ 1) :
    fill x ∈ doublyStochastic ℝ (I ⊕ J) := by
  apply mem_doublyStochastic_iff_sum.mpr
  refine ⟨?_, ?_, ?_⟩
  · intro s t
    cases s with
    | inl i =>
      cases t with
      | inl k =>
        simp only [fill]
        exact ite_nonneg (sub_nonneg.mpr (row i)) le_rfl
      | inr j => exact nonneg i j
    | inr j =>
      cases t with
      | inl i => exact nonneg i j
      | inr k =>
        simp only [fill]
        exact ite_nonneg (sub_nonneg.mpr (col j)) le_rfl
  · intro s
    cases s <;> simp [Fintype.sum_sum_type, fill]
  · intro t
    cases t <;> simp [Fintype.sum_sum_type, fill]

theorem keep_eq (p : I → J → ℝ) (σ : Equiv.Perm (I ⊕ J)) :
    kept p σ = ∑ i, ∑ j, p i j * σ.permMatrix ℝ (Sum.inl i) (Sum.inr j) := by
  unfold kept
  apply sum_congr rfl
  intro i _
  apply sum_congr rfl
  intro j _
  simp [Equiv.Perm.permMatrix, PEquiv.toMatrix, Equiv.toPEquiv, mul_ite, eq_comm]

theorem matching (p : I → J → ℝ) {x : I → J → ℝ}
    (nonneg : ∀ i j, 0 ≤ x i j) (row : ∀ i, ∑ j, x i j ≤ 1)
    (col : ∀ j, ∑ i, x i j ≤ 1) :
    ∃ σ : Equiv.Perm (I ⊕ J), ∑ i, ∑ j, p i j * x i j ≤ kept p σ := by
  obtain ⟨w, hw, hw1, h⟩ :=
    exists_eq_sum_perm_of_mem_doublyStochastic (filled nonneg row col)
  obtain ⟨τ, _, ht⟩ := exists_max_image univ (kept p) univ_nonempty
  refine ⟨τ, ?_⟩
  calc
    _ = ∑ σ, w σ * kept p σ := by
      simp only [keep_eq, Finset.mul_sum]
      rw [sum_comm (f := fun σ i => ∑ j, w σ *
        (p i j * σ.permMatrix ℝ (Sum.inl i) (Sum.inr j)))]
      apply sum_congr rfl
      intro i _
      rw [sum_comm]
      apply sum_congr rfl
      intro j _
      have e := congrArg (fun M : Matrix (I ⊕ J) (I ⊕ J) ℝ =>
        M (Sum.inl i) (Sum.inr j)) h
      simp only [Matrix.sum_apply, Matrix.smul_apply, smul_eq_mul, fill] at e
      rw [← e, Finset.mul_sum]
      apply sum_congr rfl
      intro σ _
      ring
    _ ≤ ∑ σ, w σ * kept p τ := by
      apply sum_le_sum
      exact fun σ hs => mul_le_mul_of_nonneg_left (ht σ hs) (hw σ)
    _ = kept p τ := by rw [← sum_mul, hw1, one_mul]

end PartitionAgreement
