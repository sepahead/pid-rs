import Mathlib.Analysis.Convex.Birkhoff
import Mathlib.Analysis.Convex.SpecificFunctions.Basic
import Mathlib.Analysis.SpecialFunctions.Log.Deriv
import Mathlib.Tactic.Linarith
import Mathlib.Tactic.FieldSimp
import Mathlib.Tactic.Positivity
import Mathlib.Tactic.Ring
import Mathlib.Tactic.GCongr

/- Probability masses of two partitions. Zero-mass cells make no contribution. -/
set_option autoImplicit false

namespace PartitionAgreement

noncomputable def cost (a b c : ℝ) : ℝ :=
  if c = 0 then 0 else Real.log ((a + b - c)^2 / (a * b))

variable {I J : Type} [Fintype I] [Fintype J]

noncomputable def means (p : I → J → ℝ) : ℝ :=
  ∑ i, ∑ j, p i j * cost (∑ k, p i k) (∑ k, p k j) (p i j)

noncomputable def kept [DecidableEq J] [DecidableEq I]
    (p : I → J → ℝ) (σ : Equiv.Perm (I ⊕ J)) : ℝ :=
  ∑ i, ∑ j, if σ (Sum.inl i) = Sum.inr j then p i j else 0

def Bound : Prop :=
  ∀ {A B : Type} [Fintype A] [Fintype B] [DecidableEq A] [DecidableEq B]
    (p : A → B → ℝ), (∀ i j, 0 ≤ p i j) → (∑ i, ∑ j, p i j) = 1 →
    ∃ σ : Equiv.Perm (A ⊕ B), Real.log 4 * (1 - kept p σ) ≤ means p

end PartitionAgreement
