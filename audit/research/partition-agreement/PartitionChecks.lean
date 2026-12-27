import PartitionLimit

set_option autoImplicit false
open PartitionAgreement Real

example {I J : Type} [Fintype I] [Fintype J] [DecidableEq I] [DecidableEq J]
    (p : I → J → ℝ) (hp : ∀ i j, 0 ≤ p i j) (one : (∑ i, ∑ j, p i j) = 1) :
    ∃ σ : Equiv.Perm (I ⊕ J),
      log 4 * (1 - ∑ i, ∑ j, if σ (Sum.inl i) = Sum.inr j then p i j else 0) ≤
        ∑ i, ∑ j, p i j * (if p i j = 0 then 0 else
          log (((∑ k, p i k) + (∑ k, p k j) - p i j)^2 /
            ((∑ k, p i k) * (∑ k, p k j)))) := bound p hp one

example (K : ℝ) (h : log 4 < K) (σ : Equiv.Perm (Unit ⊕ Bool)) :
    means (fun (_ : Unit) (_ : Bool) => 1/2) <
      K * (1 - kept (fun (_ : Unit) (_ : Bool) => 1/2) σ) := limit.2.2 K h σ

example (σ : Equiv.Perm (Unit ⊕ Unit)) :
    means (fun (_ : Unit) (_ : Unit) => 0) <
      log 4 * (1 - kept (fun (_ : Unit) (_ : Unit) => 0) σ) := unnormalised.2 σ

#print axioms PartitionAgreement.log_four_pos
#print axioms PartitionAgreement.credit_nonneg
#print axioms PartitionAgreement.credit_swap
#print axioms PartitionAgreement.smaller
#print axioms PartitionAgreement.larger
#print axioms PartitionAgreement.small_share
#print axioms PartitionAgreement.sum_logs
#print axioms PartitionAgreement.line
#print axioms PartitionAgreement.filled
#print axioms PartitionAgreement.keep_eq
#print axioms PartitionAgreement.matching
#print axioms PartitionAgreement.weighted
#print axioms PartitionAgreement.bound
#print axioms PartitionAgreement.limit
#print axioms PartitionAgreement.unnormalised
