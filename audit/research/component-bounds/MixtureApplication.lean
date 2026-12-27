import MomentApplication

/- Scale each net interval by the joint probability of the query row
   before adding endpoints. Unknown signs and exact zeros differ. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {n : ℕ} {σ : Fin n → Type*} {τ : Type*}
variable [∀ i, Fintype (σ i)] [Fintype τ]
variable (mixed : Bool) (P : FiniteLaw σ τ) (a : Node (Fin n))

def averageRange : ℝ × ℝ :=
  (∑ z, P.mass z*(netRange mixed P a z).1,
   ∑ z, P.mass z*(netRange mixed P a z).2)

theorem weighted_range (z : Row σ τ) :
    P.mass z*(netRange mixed P a z).1 ≤ P.mass z*atoms (localNet P z) a ∧
    P.mass z*atoms (localNet P z) a ≤ P.mass z*(netRange mixed P a z).2 := by
  rcases (P.nonneg z).eq_or_lt with he | hp
  · rw [← he]
    simp
  obtain ⟨hl,hh⟩ := moment_net mixed P a z hp
  exact ⟨mul_le_mul_of_nonneg_left hl hp.le, mul_le_mul_of_nonneg_left hh hp.le⟩

theorem moment_average :
    (averageRange mixed P a).1 ≤ meanAtom P a ∧
    meanAtom P a ≤ (averageRange mixed P a).2 := by
  exact ⟨sum_le_sum (fun z _ => (weighted_range mixed P a z).1),
    sum_le_sum (fun z _ => (weighted_range mixed P a z).2)⟩

theorem moment_sign :
    let b := averageRange mixed P a
    (0 < b.1 → 0 < meanAtom P a) ∧ (b.2 < 0 → meanAtom P a < 0) ∧
    (b.1 = 0 → b.2 = 0 → meanAtom P a = 0) := by
  obtain ⟨hl,hh⟩ := moment_average mixed P a
  exact ⟨fun h => h.trans_le hl, fun h => hh.trans_lt h,
    fun h₁ h₂ => le_antisymm (hh.trans_eq h₂) (h₁.symm.trans_le hl)⟩

theorem midpoint_relative {L U θ ε : ℝ}
    (hL : 0 < L) (hl : L ≤ θ) (hu : θ ≤ U) (h : (U-L)/(2*L) ≤ ε) :
    |(L+U)/2-θ|/θ ≤ ε := by
  have he := (div_le_iff₀ (by positivity : 0 < 2*L)).mp h
  have hn : 0 ≤ ε := (div_nonneg (sub_nonneg.mpr (hl.trans hu)) (by positivity)).trans h
  apply (div_le_iff₀ (hL.trans_le hl)).mpr
  rw [abs_le]
  constructor <;> linarith [mul_le_mul_of_nonneg_left hl hn]

end PidOrder
