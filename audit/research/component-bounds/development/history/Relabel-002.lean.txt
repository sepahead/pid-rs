import Components

/- Transport the probability law as well as the reference observation,
   ordering and component functions. This keeps empty rows at zero. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

theorem atoms_equiv {α β : Type*} [Fintype α] [Fintype β] [PartialOrder α] [PartialOrder β]
    (e : α ≃o β) (c : α → ℝ) (d : β → ℝ) (h : ∀ a, c a = d (e a)) (a : α) :
    atoms c a = atoms d (e a) := by
  have he : (fun b => atoms d (e b)) = atoms c := by
    refine unique c _ fun x => ?_
    rw [h, ← reconstruct d (e x)]
    simp only [lower, sum_filter]
    refine Fintype.sum_equiv e.toEquiv _ _ fun b => ?_
    change (if b ≤ x then atoms d (e b) else 0) =
      (if e b ≤ e x then atoms d (e b) else 0)
    simp only [e.le_iff_le]
  exact (congrFun he a).symm

variable {n m : ℕ} {σ : Fin n → Type*} {σ' : Fin m → Type*}
variable [∀ i, Fintype (σ i)] [∀ i, Fintype (σ' i)]
variable {τ τ' : Type*} [Fintype τ] [Fintype τ']

def transport (P : FiniteLaw σ τ) (e : Row σ τ ≃ Row σ' τ') : FiniteLaw σ' τ' where
  mass y := P.mass (e.symm y)
  nonneg y := P.nonneg (e.symm y)
  total := (e.symm.sum_comp P.mass).trans P.total

variable (P : FiniteLaw σ τ) (e : Row σ τ ≃ Row σ' τ') (b : Node (Fin n) ≃o Node (Fin m))

theorem transport_row (x : Row σ τ) : (transport P e).mass (e x) = P.mass x := by
  simp [transport]

/-- Equality of event membership and equality of target classes. -/
structure Respects (e : Row σ τ ≃ Row σ' τ') (b : Node (Fin n) ≃o Node (Fin m)) : Prop where
  event : ∀ z x (a : Node (Fin n)),
    mgwEvent a.val z.1 x.1 ↔ mgwEvent (b a).val (e z).1 (e x).1
  target : ∀ z x, x.2 = z.2 ↔ (e x).2 = (e z).2

variable (h : Respects e b)
include h

theorem renamed_masses (z : Row σ τ) (a : Node (Fin n)) :
    marginal P z.2 = marginal (transport P e) (e z).2 ∧
    eventMass P a.val z.1 = eventMass (transport P e) (b a).val (e z).1 ∧
    eventTargetMass P a.val z.1 z.2 =
      eventTargetMass (transport P e) (b a).val (e z).1 (e z).2 := by
  simp only [marginal, eventMass, eventTargetMass, sum_filter]
  refine ⟨?_, ?_, ?_⟩
  · refine Fintype.sum_equiv e _ _ fun x => ?_
    simp only [transport_row, h.target z x]
  · refine Fintype.sum_equiv e _ _ fun x => ?_
    simp only [transport_row, h.event z x a]
  · refine Fintype.sum_equiv e _ _ fun x => ?_
    simp only [transport_row, h.target z x, h.event z x a]

theorem renamed_components (z : Row σ τ) (a : Node (Fin n)) :
    atoms (positivePart P z) a = atoms (positivePart (transport P e) (e z)) (b a) ∧
    atoms (negativePart P z) a = atoms (negativePart (transport P e) (e z)) (b a) ∧
    atoms (localNet P z) a = atoms (localNet (transport P e) (e z)) (b a) := by
  refine ⟨atoms_equiv b _ _ ?_ a, atoms_equiv b _ _ ?_ a, atoms_equiv b _ _ ?_ a⟩
  · intro j
    rw [positivePart, positivePart, (renamed_masses P e b h z j).2.1]
  · intro j
    obtain ⟨ht, _, hv⟩ := renamed_masses P e b h z j
    rw [negativePart, negativePart, ht, hv]
  · intro j
    obtain ⟨ht, hu, hv⟩ := renamed_masses P e b h z j
    rw [localNet, localNet, ht, hu, hv]

theorem renamed_means (a : Node (Fin n)) :
    meanPositive P a = meanPositive (transport P e) (b a) ∧
    meanNegative P a = meanNegative (transport P e) (b a) ∧
    meanAtom P a = meanAtom (transport P e) (b a) := by
  refine ⟨?_, ?_, ?_⟩
  · unfold meanPositive
    refine Fintype.sum_equiv e _ _ fun x => ?_
    rw [transport_row, (renamed_components P e b h x a).1]
  · unfold meanNegative
    refine Fintype.sum_equiv e _ _ fun x => ?_
    rw [transport_row, (renamed_components P e b h x a).2.1]
  · unfold meanAtom
    refine Fintype.sum_equiv e _ _ fun x => ?_
    rw [transport_row, (renamed_components P e b h x a).2.2]

end PidOrder
