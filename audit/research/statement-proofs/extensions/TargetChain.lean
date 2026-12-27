import Components

/- Chain rule for a pair-valued target. The last atom uses the
   conditional source law. The order of nodes stays fixed. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {n : ℕ} {σ : Fin n → Type*} [∀ i, Fintype (σ i)]
variable {τ υ : Type*} [Fintype τ] [Fintype υ]

section Tables
variable (Q : FiniteLaw σ τ) (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ)

theorem byTarget : marginal Q t = ∑ r, Q.mass (r, t) := by
  simp only [marginal, sum_filter, Fintype.sum_prod_type]
  exact sum_congr rfl fun r _ => by simp

def numerator := eventTargetMass Q a.val s t

theorem byTargetEvent :
    numerator Q a s t = ∑ r with mgwEvent a.val s r, Q.mass (r, t) := by
  simp only [numerator, eventTargetMass, sum_filter, Fintype.sum_prod_type]
  refine sum_congr rfl ?_
  intro r _
  by_cases h : mgwEvent a.val s r <;> simp [h]

theorem bySourceEvent :
    eventMass Q a.val s = ∑ r with mgwEvent a.val s r, ∑ y, Q.mass (r, y) := by
  simp only [eventMass, sum_filter, Fintype.sum_prod_type]
  refine sum_congr rfl ?_
  intro r _
  by_cases h : mgwEvent a.val s r <;> simp [h]
end Tables

variable (P : FiniteLaw σ (τ × υ))

def firstLaw : FiniteLaw σ τ where
  mass x := ∑ u, P.mass (x.1, x.2, u)
  nonneg _ := sum_nonneg fun _ _ => P.nonneg _
  total := by simpa only [Fintype.sum_prod_type] using P.total

def secondLaw : FiniteLaw σ υ where
  mass x := ∑ t, P.mass (x.1, t, x.2)
  nonneg _ := sum_nonneg fun _ _ => P.nonneg _
  total := by
    have h := P.total
    simp only [Fintype.sum_prod_type] at h ⊢
    rw [← h]
    exact sum_congr rfl fun _ _ => sum_comm

def prior (t : τ) : ℝ := marginal (firstLaw P) t

theorem prior_eq (t : τ) : prior P t = ∑ r, ∑ u, P.mass (r, t, u) := by
  rw [prior, byTarget]
  rfl

theorem prior_nn (t : τ) : 0 ≤ prior P t := by
  rw [prior_eq]
  exact sum_nonneg fun _ _ => sum_nonneg fun _ _ => P.nonneg _

theorem prior_bound (s : ∀ i, σ i) (t : τ) (u : υ) :
    P.mass (s, t, u) ≤ prior P t := by
  rw [prior_eq]
  exact le_trans (single_le_sum (f := fun v => P.mass (s,t,v)) (fun v _ => P.nonneg _)
      (mem_univ u))
    (single_le_sum (fun r _ => sum_nonneg fun v _ => P.nonneg (r, t, v)) (mem_univ s))

/-- The extension at a null value integrates to zero. -/
def given (t : τ) : FiniteLaw σ υ :=
  if h : 0 < prior P t then
    { mass := fun x => P.mass (x.1, t, x.2) / prior P t
      nonneg := fun _ => div_nonneg (P.nonneg _) h.le
      total := by
        simp only [Fintype.sum_prod_type, div_eq_mul_inv, ← sum_mul]
        rw [← prior_eq, mul_inv_cancel₀ h.ne'] }
  else secondLaw P

theorem conditional_product (s : ∀ i, σ i) (t : τ) (u : υ) :
    P.mass (s,t,u) = prior P t * (given P t).mass (s,u) := by
  rcases (prior_nn P t).eq_or_lt with hz | hp
  · rw [← hz, zero_mul]
    exact le_antisymm ((prior_bound P s t u).trans_eq hz.symm) (P.nonneg _)
  · simp [given, hp, mul_div_cancel₀ _ hp.ne']

theorem first_event (a : Node (Fin n)) (s : ∀ i, σ i) :
    eventMass (firstLaw P) a.val s = eventMass P a.val s := by
  rw [bySourceEvent, bySourceEvent]
  exact sum_congr rfl fun r _ => (Fintype.sum_prod_type (fun y => P.mass (r, y))).symm

theorem split_event (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ) :
    numerator (firstLaw P) a s t = prior P t * eventMass (given P t) a.val s := by
  rw [byTargetEvent, bySourceEvent, mul_sum]
  refine sum_congr rfl ?_
  intro r _
  rw [mul_sum]
  exact sum_congr rfl fun u _ => conditional_product P r t u

theorem split_joint (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ) (u : υ) :
    numerator P a s (t,u) =
    prior P t * numerator (given P t) a s u := by
  rw [byTargetEvent, byTargetEvent, mul_sum]
  exact sum_congr rfl fun r _ => conditional_product P r t u

theorem split_marginal (t : τ) (u : υ) :
    marginal P (t,u) = prior P t * marginal (given P t) u := by
  rw [byTarget, byTarget, mul_sum]
  exact sum_congr rfl fun r _ => conditional_product P r t u

theorem supported_log {α : Type*} [Fintype α] (Q : FiniteLaw σ α) (a : Node (Fin n))
    (s : ∀ i, σ i) (t : α) (h : 0 < Q.mass (s, t)) :
    localNet Q (s,t) a =
      Real.log (numerator Q a s t) - (Real.log (marginal Q t) + Real.log (eventMass Q a.val s)) := by
  obtain ⟨ht, he, hv, _, _⟩ := positive_masses Q a (s,t) h
  rw [localNet, Real.log_div ht.ne' (mul_pos hv he).ne', Real.log_mul hv.ne' he.ne']
  rfl

theorem chain_local (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ) (u : υ)
    (h : 0 < P.mass (s,t,u)) :
    localNet P (s,t,u) a =
      localNet (firstLaw P) (s,t) a + localNet (given P t) (s,u) a := by
  have ht := h.trans_le (prior_bound P s t u)
  have hc : 0 < (given P t).mass (s,u) := by
    simp [given, ht, div_pos h ht]
  have hf : 0 < (firstLaw P).mass (s,t) :=
    h.trans_le (single_le_sum (f := fun v => P.mass (s,t,v)) (fun v _ => P.nonneg _)
      (mem_univ u))
  obtain ⟨hnu, he, hv, _, _⟩ := positive_masses (given P t) a (s,u) hc
  change 0 < numerator (given P t) a s u at hnu
  rw [supported_log P a s (t,u) h, supported_log (firstLaw P) a s t hf,
    supported_log (given P t) a s u hc, split_joint, split_marginal, split_event,
    first_event, Real.log_mul ht.ne' hnu.ne', Real.log_mul ht.ne' hv.ne',
    Real.log_mul ht.ne' he.ne']
  unfold prior
  ring

theorem chain_at_atom (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ) (u : υ)
    (h : 0 < P.mass (s,t,u)) :
    atoms (localNet P (s,t,u)) a =
      atoms (localNet (firstLaw P) (s,t)) a + atoms (localNet (given P t) (s,u)) a := by
  have he : localNet P (s,t,u) =
      localNet (firstLaw P) (s,t) + localNet (given P t) (s,u) :=
    funext fun b => chain_local P b s t u h
  rw [he, map_add]
  rfl

theorem chain_weighted (a : Node (Fin n)) (s : ∀ i, σ i) (t : τ) (u : υ) :
    P.mass (s,t,u) * atoms (localNet P (s,t,u)) a =
      P.mass (s,t,u) * atoms (localNet (firstLaw P) (s,t)) a +
      prior P t * ((given P t).mass (s,u) * atoms (localNet (given P t) (s,u)) a) := by
  rw [← mul_assoc, ← conditional_product, ← mul_add]
  rcases (P.nonneg (s,t,u)).eq_or_lt with hz | hp
  · rw [← hz, zero_mul, zero_mul]
  · rw [chain_at_atom P a s t u hp]

theorem chain (a : Node (Fin n)) :
    meanAtom P a = meanAtom (firstLaw P) a +
      ∑ t with 0 < prior P t, prior P t * meanAtom (given P t) a := by
  have he : (∑ t with 0 < prior P t, prior P t * meanAtom (given P t) a) =
      ∑ t, prior P t * meanAtom (given P t) a := by
    rw [sum_filter]
    refine sum_congr rfl ?_
    intro t _
    rcases (prior_nn P t).eq_or_lt with hz | hp
    · simp [← hz]
    · rw [ite_eq_left hp]
  rw [he]
  simp only [meanAtom, Fintype.sum_prod_type, chain_weighted, sum_add_distrib]
  congr 1
  · refine sum_congr rfl ?_
    intro s _
    refine sum_congr rfl ?_
    intro t _
    change _ = (∑ u, P.mass (s,t,u)) * _
    rw [sum_mul]
  · rw [sum_comm (s := (univ : Finset (∀ i, σ i)))]
    simp only [mul_sum]

end PidOrder
