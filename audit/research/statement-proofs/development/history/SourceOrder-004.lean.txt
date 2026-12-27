import OrderSum
import FaultTolerantInformation

/- Source families are finite sets of finite index sets. Empty cases
   remain legal for the logic. Only the atom index excludes them. -/
set_option autoImplicit false
open Finset
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*}

abbrev Family (ι : Type*) := Finset (Finset ι)

def before (a b : Family ι) : Prop := ∀ j ∈ b, ∃ i ∈ a, i ⊆ j

def minimal (a : Family ι) : Prop := ∀ i ∈ a, ∀ j ∈ a, i ⊆ j → i = j

def accepts (a : Family ι) (e : ι → Bool) : Prop :=
  ∃ i ∈ a, ∀ k ∈ i, e k = true

theorem before_iff (a b : Family ι) :
    before a b ↔ ∀ e, accepts b e → accepts a e := by
  constructor
  · rintro h e ⟨j, hj, hj'⟩
    obtain ⟨i, hi, hij⟩ := h j hj
    exact ⟨i, hi, fun k hk => hj' k (hij hk)⟩
  · intro h j hj
    obtain ⟨i, hi, he⟩ := h (fun k => decide (k ∈ j))
      ⟨j, hj, fun k hk => decide_eq_true hk⟩
    exact ⟨i, hi, fun k hk => of_decide_eq_true (he k hk)⟩

section GeneralFamilies

def included (a b : Set (Set ι)) : Prop := ∀ j ∈ b, ∃ i ∈ a, i ⊆ j

def validPattern (a : Set (Set ι)) (e : ι → Bool) : Prop :=
  ∃ i ∈ a, ∀ k ∈ i, e k = true

def irredundant (a : Set (Set ι)) : Prop :=
  ∀ i ∈ a, ∀ j ∈ a, i ⊆ j → i = j

theorem general_order (a b : Set (Set ι)) :
    included a b ↔ ∀ e, validPattern b e → validPattern a e := by
  constructor
  · rintro h e ⟨j, hj, hj'⟩
    obtain ⟨i, hi, hij⟩ := h j hj
    exact ⟨i, hi, fun k hk => hj' k (hij hk)⟩
  · intro h j hj
    obtain ⟨i, hi, he⟩ := h (fun k => decide (k ∈ j))
      ⟨j, hj, fun k hk => decide_eq_true hk⟩
    exact ⟨i, hi, fun k hk => of_decide_eq_true (he k hk)⟩

theorem general_antisymm {a b : Set (Set ι)} (ha : irredundant a)
    (hb : irredundant b) (h : included a b) (g : included b a) : a = b := by
  have oneWay : ∀ {s t : Set (Set ι)}, irredundant s → included s t →
      included t s → s ⊆ t := by
    intro s t hs hst hts i hi
    obtain ⟨j, hj, hji⟩ := hts i hi
    obtain ⟨k, hk, hkj⟩ := hst j hj
    have he := hs k hk i hi (Set.Subset.trans hkj hji)
    subst k
    exact (Set.Subset.antisymm hji hkj) ▸ hj
  exact Set.Subset.antisymm (oneWay ha h g) (oneWay hb g h)

theorem general_identify {a b : Set (Set ι)} (ha : irredundant a)
    (hb : irredundant b) (h : ∀ e, validPattern a e ↔ validPattern b e) : a = b :=
  general_antisymm ha hb ((general_order a b).mpr fun e => (h e).mpr)
    ((general_order b a).mpr fun e => (h e).mp)

def asSets (a : Family ι) : Set (Set ι) :=
  {s | ∃ i ∈ a, (i : Set ι) = s}

theorem finite_pattern (a : Family ι) (e : ι → Bool) :
    validPattern (asSets a) e ↔ accepts a e := by
  constructor
  · rintro ⟨_, ⟨i, hi, rfl⟩, h⟩
    exact ⟨i, hi, h⟩
  · rintro ⟨i, hi, h⟩
    exact ⟨i, ⟨i, hi, rfl⟩, h⟩

theorem finite_order (a b : Family ι) : included (asSets a) (asSets b) ↔ before a b := by
  simp only [general_order, before_iff, finite_pattern]

end GeneralFamilies

theorem before_refl (a : Family ι) : before a a :=
  fun i hi => ⟨i, hi, Subset.rfl⟩

theorem before_trans {a b c : Family ι} (h : before a b) (g : before b c) :
    before a c := by
  intro k hk
  obtain ⟨j, hj, hjk⟩ := g k hk
  obtain ⟨i, hi, hij⟩ := h j hj
  exact ⟨i, hi, Subset.trans hij hjk⟩

theorem mutual_subset {a b : Family ι} (ha : minimal a)
    (h : before a b) (g : before b a) : a ⊆ b := by
  intro i hi
  obtain ⟨j, hj, hji⟩ := g i hi
  obtain ⟨k, hk, hkj⟩ := h j hj
  have he := ha k hk i hi (Subset.trans hkj hji)
  subst k
  exact (Subset.antisymm hji hkj) ▸ hj

theorem before_antisymm {a b : Family ι} (ha : minimal a) (hb : minimal b)
    (h : before a b) (g : before b a) : a = b :=
  Subset.antisymm (mutual_subset ha h g) (mutual_subset hb g h)

theorem equal_patterns {a b : Family ι} (ha : minimal a) (hb : minimal b)
    (h : ∀ e, accepts a e ↔ accepts b e) : a = b :=
  before_antisymm ha hb ((before_iff a b).mpr fun e => (h e).mpr)
    ((before_iff b a).mpr fun e => (h e).mp)

section Patterns

variable {σ : ι → Type*} {τ : Type*}
abbrev Row (σ : ι → Type*) (τ : Type*) := (∀ i, σ i) × τ

def pattern (z x : Row σ τ) (i : ι) : Bool := decide (x.1 i = z.1 i)

def matchEvent (a : Family ι) (z : Row σ τ) : Set (Row σ τ) :=
  {x | ∃ j ∈ a, ∀ i ∈ j, x.1 i = z.1 i}

theorem matchEvent_iff (a : Family ι) (z x : Row σ τ) :
    x ∈ matchEvent a z ↔ accepts a (pattern z x) := by
  simp [matchEvent, accepts, pattern]

def realizes (z : Row σ τ) (d : Set (Row σ τ)) : Prop :=
  ∀ e, ∃ x ∈ d, pattern z x = e

theorem event_subset {a b : Family ι} (h : before a b) (z : Row σ τ) :
    matchEvent b z ⊆ matchEvent a z := by
  intro x hx
  exact (matchEvent_iff a z x).mpr
    ((before_iff a b).mp h _ ((matchEvent_iff b z x).mp hx))

theorem with_target {a b : Family ι} (h : before a b) (z : Row σ τ) :
    matchEvent b z ∩ {x | x.2 = z.2} ⊆ matchEvent a z ∩ {x | x.2 = z.2} :=
  fun _ hx => ⟨event_subset h z hx.1, hx.2⟩

theorem event_masses {a b : Family ι} (h : before a b) (z : Row σ τ)
    (mass : Set (Row σ τ) → ℝ) (hm : Monotone mass) :
    mass (matchEvent b z) ≤ mass (matchEvent a z) ∧
    mass (matchEvent b z ∩ {x | x.2 = z.2}) ≤ mass (matchEvent a z ∩ {x | x.2 = z.2}) :=
  ⟨hm (event_subset h z), hm (with_target h z)⟩

theorem order_on_domain {z : Row σ τ} {d : Set (Row σ τ)} (hd : realizes z d)
    (a b : Family ι) :
    before a b ↔ ∀ x ∈ d, x ∈ matchEvent b z → x ∈ matchEvent a z := by
  refine ⟨fun h _ _ hx => event_subset h z hx, fun h => (before_iff a b).mpr ?_⟩
  intro e he
  obtain ⟨x, hx, rfl⟩ := hd e
  exact (matchEvent_iff a z x).mp (h x hx ((matchEvent_iff b z x).mpr he))

theorem identify {z : Row σ τ} {d : Set (Row σ τ)} (hd : realizes z d)
    {a b : Family ι} (ha : minimal a) (hb : minimal b)
    (he : matchEvent a z ∩ d = matchEvent b z ∩ d) : a = b := by
  apply before_antisymm ha hb
  · apply (order_on_domain hd a b).mpr
    intro x hx h
    have hh : x ∈ matchEvent b z ∩ d := ⟨h, hx⟩
    rw [← he] at hh
    exact hh.1
  · apply (order_on_domain hd b a).mpr
    intro x hx h
    have hh : x ∈ matchEvent a z ∩ d := ⟨h, hx⟩
    rw [he] at hh
    exact hh.1

theorem alternates (z : Row σ τ) (r : ∀ i, σ i) (hr : ∀ i, r i ≠ z.1 i) :
    realizes z Set.univ := by
  intro e
  refine ⟨(fun i => if e i then z.1 i else r i, z.2), Set.mem_univ _, ?_⟩
  funext i
  cases h : e i <;> simp [pattern, h, hr]

end Patterns

/-- The nonempty antichains of nonempty collections. -/
def Node (ι : Type*) :=
  {a : Family ι // a.Nonempty ∧ (∀ i ∈ a, i.Nonempty) ∧ minimal a}

instance [Fintype ι] : Fintype (Node ι) := by unfold Node; infer_instance

instance : PartialOrder (Node ι) where
  le a b := before a.val b.val
  le_refl _ := before_refl _
  le_trans _ _ _ := before_trans
  le_antisymm a b h g :=
    Subtype.ext (before_antisymm a.property.2.2 b.property.2.2 h g)

variable {n : ℕ}

theorem order_agrees (a b : Node (Fin n)) :
    a ≤ b ↔ FaultTolerantInformation.RedLE a.val b.val := Iff.rfl

def threshold (f : ℕ) (hf : f < n) : Node (Fin n) := by
  refine ⟨univ.powersetCard (n - f), ?_, ?_, ?_⟩
  · obtain ⟨a, ha, hc⟩ := exists_subset_card_eq
      (show n - f ≤ (univ : Finset (Fin n)).card by simp)
    exact ⟨a, mem_powersetCard.mpr ⟨ha, hc⟩⟩
  · intro i hi
    exact card_pos.mp ((mem_powersetCard.mp hi).2.symm ▸ Nat.sub_pos_of_lt hf)
  · intro i hi j hj hij
    apply eq_of_subset_of_card_le hij
    exact le_of_eq ((mem_powersetCard.mp hj).2.trans (mem_powersetCard.mp hi).2.symm)

theorem threshold_zero (hn : 0 < n) :
    (threshold 0 hn).val = {univ} := by
  ext i
  rw [mem_singleton]
  change i ∈ univ.powersetCard (n - 0) ↔ _
  rw [mem_powersetCard, Nat.sub_zero]
  constructor
  · intro h
    apply eq_of_subset_of_card_le h.1
    simp [h.2]
  · rintro rfl
    simp

theorem threshold_top (hn : 0 < n) (a : Node (Fin n)) : a ≤ threshold 0 hn := by
  change before a.val (threshold 0 hn).val
  rw [threshold_zero]
  intro j hj
  obtain rfl := mem_singleton.mp hj
  obtain ⟨i, hi⟩ := a.property.1
  exact ⟨i, hi, subset_univ i⟩


theorem threshold_chain (f g : ℕ) (hf : f < n) (hg : g < n) (h : f ≤ g) :
    threshold g hg ≤ threshold f hf := by
  intro j hj
  have hjc := (mem_powersetCard.mp hj).2
  obtain ⟨i, hij, hi⟩ := exists_subset_card_eq
    (show n - g ≤ j.card by rw [hjc]; omega)
  exact ⟨i, mem_powersetCard.mpr ⟨subset_univ _, hi⟩, hij⟩

end PidOrder
