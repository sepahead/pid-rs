import FaultScore

/- Two ways to form a signed atom. Finite laws may have unoccupied
   outcomes. The conditional event is interpreted only on support. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
variable {τ : Type*} [Fintype τ] (P : FiniteLaw σ τ)
variable (z : Row σ τ) (a : Node (Fin n))

def positivePart (a : Node (Fin n)) : ℝ := -Real.log (eventMass P a.val z.1)

def negativePart (a : Node (Fin n)) : ℝ :=
  Real.log (marginal P z.2 / eventTargetMass P a.val z.1 z.2)

def signedDifference (z : Row σ τ) (a : Node (Fin n)) : ℝ :=
  atoms (positivePart P z) a - atoms (negativePart P z) a

def meanPositive (a : Node (Fin n)) : ℝ := ∑ x, P.mass x * atoms (positivePart P x) a

def meanNegative (a : Node (Fin n)) : ℝ := ∑ x, P.mass x * atoms (negativePart P x) a

theorem difference (hz : 0 < P.mass z) :
    localNet P z a = positivePart P z a - negativePart P z a := by
  obtain ⟨ht, he, hv, _, _⟩ := positive_masses P a z hz
  unfold localNet positivePart negativePart
  rw [Real.log_div ht.ne' (mul_pos hv he).ne', Real.log_mul hv.ne' he.ne',
    Real.log_div hv.ne' ht.ne']
  ring

theorem local_atom (hz : 0 < P.mass z) :
    atoms (localNet P z) a = signedDifference P z a := by
  have h : localNet P z = fun b => positivePart P z b - negativePart P z b :=
    funext fun b => difference P z b hz
  rw [h, subtract]
  rfl

theorem weighted_atom :
    P.mass z * atoms (localNet P z) a = P.mass z * signedDifference P z a := by
  rcases (P.nonneg z).eq_or_lt with h | h
  · rw [← h, zero_mul, zero_mul]
  · rw [local_atom P z a h]

theorem mean_atom : meanAtom P a = meanPositive P a - meanNegative P a := by
  unfold meanAtom meanPositive meanNegative
  rw [← sum_sub_distrib]
  refine sum_congr rfl ?_
  intro x _
  rw [weighted_atom, signedDifference, mul_sub]

theorem component_cost (f : ℕ) (hf : f < n) :
    information P - cumulative P (threshold f hf) =
      ∑ b with ¬b ≤ threshold f hf, (meanPositive P b - meanNegative P b) := by
  rw [information_cost]
  exact sum_congr rfl fun b _ => mean_atom P b

theorem local_components (hz : 0 < P.mass z) :
    ∑ b ∈ lower a, signedDifference P z b = localNet P z a := by
  simp_rw [← local_atom P z _ hz]
  exact reconstruct (localNet P z) a

theorem mean_components :
    ∑ b ∈ lower a, (meanPositive P b - meanNegative P b) = cumulative P a := by
  simp_rw [← mean_atom, ← invert_after_average]
  exact reconstruct (cumulative P) a

theorem joint_identity (hn : 0 < n) :
    localNet P z (threshold 0 hn) =
      Real.log (P.mass z / (sourceMass P z.1 * marginal P z.2)) := by
  obtain ⟨ht, he⟩ := top_masses P hn z
  rw [localNet, ht, he, mul_comm (marginal P z.2)]

theorem full_sum (hn : 0 < n) :
    ∑ b, (meanPositive P b - meanNegative P b) = information P := by
  have h : lower (threshold 0 hn) = univ := by
    ext b
    simp [mem_lower, threshold_top]
  rw [← h, mean_components, no_fault]

theorem source_expectation (g : (∀ i, σ i) → ℝ) :
    ∑ x, P.mass x * g x.1 = ∑ s, sourceMass P s * g s := by
  simp only [sourceMass, sum_mul, sum_filter]
  symm
  rw [sum_comm]
  exact sum_congr rfl fun x _ => by simp

theorem source_event (s : ∀ i, σ i) :
    eventMass P a.val s = ∑ y with mgwEvent a.val s y, sourceMass P y := by
  have h := source_expectation P (fun y => if mgwEvent a.val s y then 1 else 0)
  simpa only [eventMass, sum_filter, mul_ite, mul_one, mul_zero] using h

def sourceFunctional (p : (∀ i, σ i) → ℝ) (b : Node (Fin n)) : ℝ :=
  ∑ s with 0 < p s, p s * (-Real.log (∑ y with mgwEvent b.val s y, p y))

theorem source_factor :
    ∑ x, P.mass x * positivePart P x a = sourceFunctional (sourceMass P) a := by
  unfold positivePart sourceFunctional
  rw [source_expectation P (fun s => -Real.log (eventMass P a.val s)), sum_filter]
  refine sum_congr rfl ?_
  intro s _
  have hn : 0 ≤ sourceMass P s := sum_nonneg fun x _ => P.nonneg x
  rcases hn.eq_or_lt with hz | hp
  · simp [← hz]
  · rw [ite_eq_left hp, source_event]

theorem source_atom :
    meanPositive P a = atoms (sourceFunctional (sourceMass P)) a := by
  have h : (fun b => ∑ x, P.mass x * positivePart P x b) = sourceFunctional (sourceMass P) :=
    funext fun b => source_factor P b
  rw [← h, average]
  rfl

theorem same_sources {υ : Type*} [Fintype υ] (Q : FiniteLaw σ υ)
    (h : sourceMass P = sourceMass Q) :
    (∑ x, P.mass x * positivePart P x a) = (∑ x, Q.mass x * positivePart Q x a) ∧
    meanPositive P a = meanPositive Q a := by
  rw [source_factor, source_factor, source_atom, source_atom, h]
  exact ⟨rfl, rfl⟩

end PidOrder
