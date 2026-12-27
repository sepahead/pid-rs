import SourceOrder
import Mathlib.Analysis.SpecialFunctions.Log.Basic
import Mathlib.Tactic.Ring

/- The signed MGW cumulative from the event probabilities. Interpret a
   conditional only where its denominator is positive. Each contribution
   with zero joint weight is zero. All logarithms are natural. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
variable {τ : Type*} [Fintype τ] (P : FiniteLaw σ τ)

def marginal (t : τ) : ℝ := ∑ z with z.2 = t, P.mass z

def sourceMass (s : ∀ i, σ i) : ℝ := ∑ z with z.1 = s, P.mass z

def forecast (a : Family (Fin n)) (s : ∀ i, σ i) (t : τ) : ℝ :=
  eventTargetMass P a s t / eventMass P a s

def localNet (z : Row σ τ) (a : Node (Fin n)) : ℝ :=
  Real.log (eventTargetMass P a.val z.1 z.2 /
    (marginal P z.2 * eventMass P a.val z.1))

def cumulative (a : Node (Fin n)) : ℝ := ∑ z, P.mass z * localNet P z a

def entropy : ℝ := ∑ t, marginal P t * (-Real.log (marginal P t))

def logLoss (a : Node (Fin n)) : ℝ :=
  ∑ z, P.mass z * (-Real.log (forecast P a.val z.1 z.2))

def information : ℝ :=
  ∑ z, P.mass z * Real.log (P.mass z / (sourceMass P z.1 * marginal P z.2))

def meanAtom (a : Node (Fin n)) : ℝ :=
  ∑ z, P.mass z * atoms (localNet P z) a

omit [∀ i, Fintype (σ i)] [Fintype τ] in
theorem finite_event_agrees (a : Family (Fin n)) (z x : Row σ τ) :
    x ∈ matchEvent a z ↔ mgwEvent a z.1 x.1 := Iff.rfl

theorem finite_masses {a b : Family (Fin n)} (h : before a b) (z : Row σ τ) :
    eventMass P b z.1 ≤ eventMass P a z.1 ∧
    eventTargetMass P b z.1 z.2 ≤ eventTargetMass P a z.1 z.2 := by
  constructor
  · apply sum_le_sum_of_subset_of_nonneg _ (fun x _ _ => P.nonneg x)
    intro x hx
    obtain ⟨hu, he⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨hu, mgwEvent_mono h he⟩
  · apply sum_le_sum_of_subset_of_nonneg _ (fun x _ _ => P.nonneg x)
    intro x hx
    obtain ⟨hu, he, ht⟩ := mem_filter.mp hx
    exact mem_filter.mpr ⟨hu, mgwEvent_mono h he, ht⟩

theorem positive_masses (a : Node (Fin n)) (z : Row σ τ) (h : 0 < P.mass z) :
    0 < eventTargetMass P a.val z.1 z.2 ∧ 0 < eventMass P a.val z.1 ∧
    0 < marginal P z.2 ∧ 0 < sourceMass P z.1 ∧ 0 < forecast P a.val z.1 z.2 := by
  obtain ⟨i, hi⟩ := a.property.1
  have he : mgwEvent a.val z.1 z.1 := ⟨i, hi, fun _ _ => rfl⟩
  have ht : 0 < eventTargetMass P a.val z.1 z.2 :=
    h.trans_le (single_le_sum (fun x _ => P.nonneg x) (mem_filter.mpr ⟨mem_univ _, he, rfl⟩))
  have hs : 0 < eventMass P a.val z.1 :=
    h.trans_le (single_le_sum (fun x _ => P.nonneg x) (mem_filter.mpr ⟨mem_univ _, he⟩))
  have hv : 0 < marginal P z.2 :=
    h.trans_le (single_le_sum (fun x _ => P.nonneg x) (mem_filter.mpr ⟨mem_univ _, rfl⟩))
  have hu : 0 < sourceMass P z.1 :=
    h.trans_le (single_le_sum (fun x _ => P.nonneg x) (mem_filter.mpr ⟨mem_univ _, rfl⟩))
  exact ⟨ht, hs, hv, hu, div_pos ht hs⟩

theorem normalized (a : Family (Fin n)) (s : ∀ i, σ i) (h : 0 < eventMass P a s) :
    (∀ t, 0 ≤ forecast P a s t) ∧ ∑ t, forecast P a s t = 1 := by
  constructor
  · intro t
    exact div_nonneg (sum_nonneg (fun z _ => P.nonneg z)) h.le
  · unfold forecast eventTargetMass eventMass
    simp only [div_eq_mul_inv, ← sum_mul]
    rw [← div_eq_mul_inv]
    refine (div_eq_iff h.ne').mpr ?_
    rw [one_mul]
    unfold eventMass
    simp only [sum_filter]
    rw [sum_comm]
    refine sum_congr rfl ?_
    intro z _
    by_cases hz : mgwEvent a s z.1 <;> simp [hz]

theorem local_gain (a : Node (Fin n)) (z : Row σ τ) (h : 0 < P.mass z) :
    localNet P z a = Real.log (forecast P a.val z.1 z.2) - Real.log (marginal P z.2) := by
  obtain ⟨ht, hs, hv, _, _⟩ := positive_masses P a z h
  unfold localNet forecast
  rw [Real.log_div ht.ne' (mul_pos hv hs).ne', Real.log_mul hv.ne' hs.ne',
      Real.log_div ht.ne' hs.ne']
  ring

theorem marginal_sum (f : τ → ℝ) :
    ∑ t, marginal P t * f t = ∑ z, P.mass z * f z.2 := by
  simp only [marginal, sum_mul, sum_filter]
  rw [sum_comm]
  exact sum_congr rfl fun z _ => by simp

theorem score_identity (a : Node (Fin n)) :
    cumulative P a = entropy P - logLoss P a := by
  unfold cumulative entropy logLoss
  rw [marginal_sum P (fun t => -Real.log (marginal P t)), ← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro z _
  rcases (P.nonneg z).eq_or_lt with hz | hz
  · simp [← hz]
  · rw [local_gain P a z hz]
    ring

omit [∀ i, Fintype (σ i)] in
theorem full_event (hn : 0 < n) (r s : ∀ i, σ i) :
    mgwEvent (threshold 0 hn).val r s ↔ s = r := by
  rw [threshold_zero]
  simp [mgwEvent, funext_iff]

theorem top_masses (hn : 0 < n) (z : Row σ τ) :
    eventTargetMass P (threshold 0 hn).val z.1 z.2 = P.mass z ∧
    eventMass P (threshold 0 hn).val z.1 = sourceMass P z.1 := by
  constructor
  · unfold eventTargetMass
    have he : univ.filter (fun x : Row σ τ =>
        mgwEvent (threshold 0 hn).val z.1 x.1 ∧ x.2 = z.2) =
        ({z} : Finset (Row σ τ)) := by
      ext x
      simp only [mem_filter, mem_univ, true_and, full_event, mem_singleton, Prod.ext_iff]
    rw [he, sum_singleton]
  · simp only [eventMass, sourceMass, full_event]

theorem no_fault (hn : 0 < n) : cumulative P (threshold 0 hn) = information P := by
  refine sum_congr rfl ?_
  intro z _
  obtain ⟨ht, hs⟩ := top_masses P hn z
  unfold localNet
  rw [ht, hs, mul_comm (marginal P z.2)]

theorem invert_after_average (a : Node (Fin n)) :
    atoms (cumulative P) a = meanAtom P a :=
  average P.mass (localNet P) a

theorem information_cost (f : ℕ) (hf : f < n) :
    information P - cumulative P (threshold f hf) =
      ∑ b with ¬b ≤ threshold f hf, meanAtom P b := by
  have hn := lt_of_le_of_lt (Nat.zero_le f) hf
  rw [← no_fault P hn, cost _ _ _ (threshold_top hn)]
  exact sum_congr rfl fun b _ => invert_after_average P b

end PidOrder
