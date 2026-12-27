import Relabel

/- Arbitrary bijections of indices, individual alphabets and the target.
   The source types may be different at different indices. -/
set_option autoImplicit false
open Finset FaultTolerantInformation
open scoped Classical
noncomputable section

namespace PidOrder

variable {α β : Type*}

def branchMap (e : α ≃ β) : Finset α ↪ Finset β :=
  ⟨Finset.map e.toEmbedding, Finset.map_injective _⟩

theorem mem_branch (e : α ≃ β) (i : α) (s : Finset α) :
    e i ∈ branchMap e s ↔ i ∈ s := by simp [branchMap]

theorem unmap_branch (e : α ≃ β) (s : Finset α) :
    branchMap e.symm (branchMap e s) = s := by
  ext i
  have h := mem_branch e.symm (e i) (branchMap e s)
  simpa only [e.symm_apply_apply, mem_branch e] using h

def nodeMap (e : α ≃ β) (a : Node α) : Node β := by
  refine ⟨a.val.map (branchMap e), map_nonempty.mpr a.property.1, ?_, ?_⟩
  · intro j hj
    obtain ⟨i, hi, rfl⟩ := mem_map.mp hj
    exact map_nonempty.mpr (a.property.2.1 i hi)
  · intro i hi j hj hij
    obtain ⟨x, hx, rfl⟩ := mem_map.mp hi
    obtain ⟨y, hy, rfl⟩ := mem_map.mp hj
    exact congrArg (branchMap e) (a.property.2.2 x hx y hy (map_subset_map.mp hij))

theorem mem_nodeMap (e : α ≃ β) (a : Node α) (j : Finset β) :
    j ∈ (nodeMap e a).val ↔ ∃ i ∈ a.val, branchMap e i = j := mem_map

theorem unmap_node (e : α ≃ β) (a : Node α) : nodeMap e.symm (nodeMap e a) = a := by
  apply Subtype.ext
  ext i
  rw [mem_nodeMap]
  constructor
  · rintro ⟨j, hj, rfl⟩
    obtain ⟨x, hx, rfl⟩ := (mem_nodeMap e a j).mp hj
    rwa [unmap_branch]
  · intro hi
    exact ⟨_, (mem_nodeMap e a _).mpr ⟨i, hi, rfl⟩, unmap_branch e i⟩

theorem nodeMap_mono (e : α ≃ β) {a b : Node α} (h : a ≤ b) :
    nodeMap e a ≤ nodeMap e b := by
  intro j hj
  obtain ⟨i, hi, rfl⟩ := (mem_nodeMap e b j).mp hj
  obtain ⟨x, hx, hxi⟩ := (show before a.val b.val from h) i hi
  exact ⟨_, (mem_nodeMap e a _).mpr ⟨x, hx, rfl⟩, map_subset_map.mpr hxi⟩

def nodeIso (e : α ≃ β) : Node α ≃o Node β where
  toEquiv := ⟨nodeMap e, nodeMap e.symm, unmap_node e, unmap_node e.symm⟩
  map_rel_iff' := by
    intro a b
    change nodeMap e a ≤ nodeMap e b ↔ a ≤ b
    refine ⟨fun h => ?_, nodeMap_mono e⟩
    have hg := nodeMap_mono e.symm h
    rwa [unmap_node, unmap_node] at hg

variable {n m : ℕ} {σ : Fin n → Type*} {σ' : Fin m → Type*} {τ τ' : Type*}
variable (e : Fin n ≃ Fin m) (f : ∀ i, σ i ≃ σ' (e i)) (t : τ ≃ τ')

def outcomeIso : Row σ τ ≃ Row σ' τ' :=
  Equiv.prodCongr (Equiv.piCongr e f) t

theorem rename_values :
    Respects (outcomeIso e f t) (nodeIso e) := by
  constructor
  · intro z x a
    change mgwEvent a.val z.1 x.1 ↔
      mgwEvent (nodeMap e a).val ((e.piCongr f) z.1) ((e.piCongr f) x.1)
    constructor
    · rintro ⟨s, hs, he⟩
      refine ⟨branchMap e s, (mem_nodeMap _ _ _).mpr ⟨s, hs, rfl⟩, ?_⟩
      intro i hi
      obtain ⟨j, hj, rfl⟩ := mem_map.mp hi
      change ((e.piCongr f) x.1) (e j) = ((e.piCongr f) z.1) (e j)
      rw [Equiv.piCongr_apply_apply, Equiv.piCongr_apply_apply, he j hj]
    · rintro ⟨s, hs, he⟩
      obtain ⟨j, hj, rfl⟩ := (mem_nodeMap e a s).mp hs
      refine ⟨j, hj, ?_⟩
      intro i hi
      have h := he (e i) ((mem_branch e i j).mpr hi)
      rw [Equiv.piCongr_apply_apply, Equiv.piCongr_apply_apply] at h
      exact (f i).injective h
  · intro z x
    exact t.injective.eq_iff.symm

variable [∀ i, Fintype (σ i)] [∀ i, Fintype (σ' i)]
variable [Fintype τ] [Fintype τ'] (P : FiniteLaw σ τ) (a : Node (Fin n))

theorem rename_local (z : Row σ τ) :
    let Q := transport P (outcomeIso e f t)
    let y := outcomeIso e f t z
    let b := nodeMap e a
    atoms (positivePart P z) a = atoms (positivePart Q y) b ∧
    atoms (negativePart P z) a = atoms (negativePart Q y) b ∧
    atoms (localNet P z) a = atoms (localNet Q y) b :=
  renamed_components P _ _ (rename_values e f t) z a

theorem rename_average :
    let Q := transport P (outcomeIso e f t)
    let b := nodeMap e a
    meanPositive P a = meanPositive Q b ∧ meanNegative P a = meanNegative Q b ∧
    meanAtom P a = meanAtom Q b :=
  renamed_means P _ _ (rename_values e f t) a

end PidOrder
