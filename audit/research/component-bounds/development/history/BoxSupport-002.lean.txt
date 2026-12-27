import BoxBounds
import Components

/- Agreement-pattern probabilities come from the original joint law.
   Condition on the target of an occupied observation only. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*} [Fintype ι]

structure PatternLaw (ι : Type*) [Fintype ι] where
  cell : Finset ι → ℝ
  total : ∑ i, cell i = 1
  nonneg : ∀ i, 0 ≤ cell i
  full : 0 < cell univ

theorem transfer (p q : PatternLaw ι)
    (h : ∀ i, 0 < q.cell i → 0 < p.cell i) (a : Node ι) :
    0 < atoms (exclusions q.cell) a → 0 < atoms (exclusions p.cell) a := by
  rw [component_positive p.total p.nonneg p.full, component_positive q.total q.nonneg q.full]
  exact fun H i hi => h i (H i hi)

variable {n : ℕ} {σ : Fin n → Type*} {τ : Type*}

def same (z x : Row σ τ) : Finset (Fin n) := univ.filter fun i => x.1 i = z.1 i

theorem covered_iff (z x : Row σ τ) (a : Node (Fin n)) :
    same z x ∈ covered a ↔ mgwEvent a.val z.1 x.1 := by
  simp [mem_covered, same, mgwEvent, Finset.subset_iff]

variable [∀ i, Fintype (σ i)] [Fintype τ]

def groupLaw (z : Row σ τ) (w : Row σ τ → ℝ)
    (ht : ∑ x, w x = 1) (hw : ∀ x, 0 ≤ w x) (hz : 0 < w z) : PatternLaw (Fin n) where
  cell i := ∑ x with same z x = i, w x
  total := by
    simp only [sum_filter]
    rw [sum_comm]
    simpa using ht
  nonneg _ := sum_nonneg fun x _ => hw x
  full := by
    have h : same z z = univ := by ext; simp [same]
    exact hz.trans_le (single_le_sum (fun x _ => hw x) (mem_filter.mpr ⟨mem_univ _, h⟩))

theorem grouped_event (z : Row σ τ) (w : Row σ τ → ℝ)
    (ht : ∑ x, w x = 1) (hw : ∀ x, 0 ≤ w x) (hz : 0 < w z) (a : Node (Fin n)) :
    eventSum (groupLaw z w ht hw hz).cell a = ∑ x with mgwEvent a.val z.1 x.1, w x := by
  simp only [eventSum, groupLaw, sum_filter]
  rw [sum_comm]
  refine sum_congr rfl fun x _ => ?_
  simp [covered_iff]

variable (P : FiniteLaw σ τ) (z : Row σ τ)

theorem marginal_pos (hz : 0 < P.mass z) : 0 < marginal P z.2 :=
  hz.trans_le (single_le_sum (fun x _ => P.nonneg x)
    (mem_filter.mpr ⟨mem_univ _, rfl⟩))

def restricted (x : Row σ τ) : ℝ :=
  if x.2 = z.2 then P.mass x / marginal P z.2 else 0

theorem restricted_total (hz : 0 < P.mass z) : ∑ x, restricted P z x = 1 := by
  unfold restricted
  rw [← sum_filter, ← sum_div]
  exact div_self (marginal_pos P z hz).ne'

theorem restricted_nonneg (hz : 0 < P.mass z) (x : Row σ τ) : 0 ≤ restricted P z x := by
  unfold restricted
  split
  · exact div_nonneg (P.nonneg x) (marginal_pos P z hz).le
  · exact le_rfl

theorem restricted_pos (hz : 0 < P.mass z) : 0 < restricted P z z := by
  simpa [restricted] using (div_pos hz (marginal_pos P z hz))

def givenSource (hz : 0 < P.mass z) : PatternLaw (Fin n) :=
  groupLaw z P.mass P.total P.nonneg hz

def givenTarget (hz : 0 < P.mass z) : PatternLaw (Fin n) :=
  groupLaw z (restricted P z) (restricted_total P z hz) (restricted_nonneg P z hz)
    (restricted_pos P z hz)

theorem informative (hz : 0 < P.mass z) :
    positivePart P z = exclusions (givenSource P z hz).cell := by
  ext a
  rw [positivePart, exclusions, givenSource, grouped_event]
  rfl

theorem misinformative (hz : 0 < P.mass z) :
    negativePart P z = exclusions (givenTarget P z hz).cell := by
  ext a
  rw [negativePart, exclusions, givenTarget, grouped_event]
  have h : (∑ x with mgwEvent a.val z.1 x.1, restricted P z x) =
      eventTargetMass P a.val z.1 z.2 / marginal P z.2 := by
    simp only [restricted, ← sum_filter, filter_filter, ← sum_div, eventTargetMass]
  rw [h, ← Real.log_inv, inv_div]

theorem conditional_support (hz : 0 < P.mass z) (i : Finset (Fin n)) :
    marginal P z.2 * (givenTarget P z hz).cell i ≤ (givenSource P z hz).cell i := by
  simp only [givenSource, givenTarget, groupLaw, mul_sum]
  refine sum_le_sum fun x _ => ?_
  unfold restricted
  split
  · rw [mul_div_cancel₀ _ (marginal_pos P z hz).ne']
  · simpa using P.nonneg x

variable (a : Node (Fin n))

theorem local_nonneg (hz : 0 < P.mass z) :
    0 ≤ atoms (positivePart P z) a ∧ 0 ≤ atoms (negativePart P z) a := by
  rw [informative P z hz, misinformative P z hz]
  let p := givenSource P z hz
  let q := givenTarget P z hz
  exact ⟨component_nonneg p.total p.nonneg p.full a, component_nonneg q.total q.nonneg q.full a⟩

theorem local_criterion (hz : 0 < P.mass z) :
    (atoms (positivePart P z) a = 0 ↔ ∃ i ∈ gaps a, (givenSource P z hz).cell i = 0) ∧
    (atoms (negativePart P z) a = 0 ↔ ∃ i ∈ gaps a, (givenTarget P z hz).cell i = 0) := by
  rw [informative P z hz, misinformative P z hz]
  let p := givenSource P z hz
  let q := givenTarget P z hz
  exact ⟨component_zero p.total p.nonneg p.full a, component_zero q.total q.nonneg q.full a⟩

theorem local_transfer (hz : 0 < P.mass z) :
    0 < atoms (negativePart P z) a → 0 < atoms (positivePart P z) a := by
  rw [informative P z hz, misinformative P z hz]
  apply transfer
  exact fun i hi => (mul_pos (marginal_pos P z hz) hi).trans_le (conditional_support P z hz i)

theorem weighted_nonneg :
    0 ≤ P.mass z * atoms (positivePart P z) a ∧ 0 ≤ P.mass z * atoms (negativePart P z) a := by
  rcases (P.nonneg z).eq_or_lt with h | h
  · simp [← h]
  · obtain ⟨hl, hr⟩ := local_nonneg P z a h
    exact ⟨mul_nonneg h.le hl, mul_nonneg h.le hr⟩

theorem mean_nonneg : 0 ≤ meanPositive P a ∧ 0 ≤ meanNegative P a :=
  ⟨sum_nonneg (fun x _ => (weighted_nonneg P x a).1),
   sum_nonneg (fun x _ => (weighted_nonneg P x a).2)⟩

theorem mean_zero_iff (g : Row σ τ → ℝ) (hg : ∀ x, 0 ≤ P.mass x * g x) :
    (∑ x, P.mass x * g x) = 0 ↔ ∀ x, 0 < P.mass x → g x = 0 := by
  rw [sum_eq_zero_iff_of_nonneg fun x _ => hg x]
  constructor
  · intro h x hx
    exact (mul_eq_zero.mp (h x (mem_univ _))).resolve_left hx.ne'
  · intro h x _
    rcases (P.nonneg x).eq_or_lt with hx | hx
    · rw [← hx, zero_mul]
    · rw [h x hx, mul_zero]

theorem mean_criterion :
    (meanPositive P a = 0 ↔
      ∀ x, ∀ hx : 0 < P.mass x, ∃ i ∈ gaps a, (givenSource P x hx).cell i = 0) ∧
    (meanNegative P a = 0 ↔
      ∀ x, ∀ hx : 0 < P.mass x, ∃ i ∈ gaps a, (givenTarget P x hx).cell i = 0) := by
  constructor
  · unfold meanPositive
    rw [mean_zero_iff P _ (fun x => (weighted_nonneg P x a).1)]
    exact forall_congr' fun x => forall_congr' fun hx => (local_criterion P x a hx).1
  · unfold meanNegative
    rw [mean_zero_iff P _ (fun x => (weighted_nonneg P x a).2)]
    exact forall_congr' fun x => forall_congr' fun hx => (local_criterion P x a hx).2

theorem mean_transfer (h : 0 < meanNegative P a) : 0 < meanPositive P a := by
  refine lt_of_le_of_ne (mean_nonneg P a).1 ?_
  intro he
  apply h.ne'
  exact (mean_zero_iff P (fun x => atoms (negativePart P x) a)
    (fun x => (weighted_nonneg P x a).2)).mpr (by
      intro x hx
      have hp := (mean_zero_iff P (fun x => atoms (positivePart P x) a)
        (fun x => (weighted_nonneg P x a).1)).mp he.symm x hx
      rcases (local_nonneg P x a hx).2.eq_or_lt with h0 | h0
      · exact h0.symm
      · exact ((local_transfer P x a hx h0).ne' hp).elim)

end PidOrder
