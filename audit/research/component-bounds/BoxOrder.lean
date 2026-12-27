import SourceOrder
import Mathlib.Data.Nat.Choose.Sum
import Mathlib.Analysis.SpecialFunctions.Log.Basic

/- A Boolean upper set describes every possible agreement pattern.
   No pattern is discarded when its probability is zero. -/
set_option autoImplicit false
open Finset
open scoped Classical
noncomputable section

namespace PidOrder

variable {ι : Type*} [Fintype ι]

def covered (a : Node ι) : Family ι :=
  univ.filter (fun x => ∃ j ∈ a.val, j ⊆ x)

theorem mem_covered {a : Node ι} {x : Finset ι} :
    x ∈ covered a ↔ ∃ j ∈ a.val, j ⊆ x := by simp [covered]

theorem covers_more {a : Node ι} {x y : Finset ι} (hx : x ∈ covered a) (h : x ⊆ y) :
    y ∈ covered a := by
  obtain ⟨j, hj, hjx⟩ := mem_covered.mp hx
  exact mem_covered.mpr ⟨j, hj, Subset.trans hjx h⟩

theorem full_covered (a : Node ι) : univ ∈ covered a := by
  obtain ⟨i, hi⟩ := a.property.1
  exact mem_covered.mpr ⟨i, hi, subset_univ i⟩

theorem empty_uncovered (a : Node ι) : ∅ ∉ covered a := by
  intro h
  obtain ⟨i, hi, hi'⟩ := mem_covered.mp h
  obtain ⟨j, hj⟩ := a.property.2.1 i hi
  exact notMem_empty _ (hi' hj)

theorem covered_order (a b : Node ι) : a ≤ b ↔ covered b ⊆ covered a := by
  constructor
  · intro h x hx
    obtain ⟨j, hj, hjx⟩ := mem_covered.mp hx
    obtain ⟨i, hi, hij⟩ := (show before a.val b.val from h) j hj
    exact mem_covered.mpr ⟨i, hi, Subset.trans hij hjx⟩
  · intro h
    change before a.val b.val
    exact fun j hj => mem_covered.mp (h (mem_covered.mpr ⟨j, hj, Subset.rfl⟩))

def gaps (a : Node ι) : Family ι :=
  univ.filter fun x => x ∉ covered a ∧ ∀ y, x ⊆ y → y ∉ covered a → y = x

theorem mem_gaps {a : Node ι} {x : Finset ι} :
    x ∈ gaps a ↔ x ∉ covered a ∧ ∀ y, x ⊆ y → y ∉ covered a → y = x := by
  simp [gaps]

theorem extend_gap {a : Node ι} {x : Finset ι} (hx : x ∉ covered a) :
    ∃ y ∈ gaps a, x ⊆ y := by
  let d : Family ι := univ.filter (fun s => x ⊆ s ∧ s ∉ covered a)
  have hd : d.Nonempty := ⟨x, mem_filter.mpr ⟨mem_univ _, Subset.rfl, hx⟩⟩
  obtain ⟨y, hy, hmax⟩ := exists_max_image d Finset.card hd
  obtain ⟨_, hxy, hy'⟩ := mem_filter.mp hy
  refine ⟨y, mem_gaps.mpr ⟨hy', ?_⟩, hxy⟩
  intro z hyz hz
  exact (eq_of_subset_of_card_le hyz (hmax _ (mem_filter.mpr
    ⟨mem_univ _, Subset.trans hxy hyz, hz⟩))).symm

theorem gaps_nonempty (a : Node ι) : (gaps a).Nonempty := by
  obtain ⟨x, hx, _⟩ := extend_gap (empty_uncovered a)
  exact ⟨x, hx⟩

theorem no_common_gap (a : Node ι) : Disjoint (covered a) (gaps a) :=
  disjoint_left.mpr fun _ h h' => (mem_gaps.mp h').1 h

theorem strict_cross {a b : Node ι} (h : b ≤ a) (hne : b ≠ a) :
    (gaps a ∩ covered b).Nonempty := by
  have hn : ¬covered b ⊆ covered a :=
    fun he => hne (le_antisymm h ((covered_order a b).mpr he))
  obtain ⟨x, hx, hx'⟩ := not_subset.mp hn
  obtain ⟨y, hy, hxy⟩ := extend_gap hx'
  exact ⟨y, mem_inter.mpr ⟨hy, covers_more hx hxy⟩⟩

def firstSets (c : Family ι) : Family ι :=
  c.filter fun x => ∀ y ∈ c, y ⊆ x → y = x

theorem below_first {c : Family ι} {x : Finset ι} (hx : x ∈ c) :
    ∃ y ∈ firstSets c, y ⊆ x := by
  let d := c.filter (fun s => s ⊆ x)
  obtain ⟨y, hy, hmin⟩ := exists_min_image d Finset.card
    ⟨x, mem_filter.mpr ⟨hx, Subset.rfl⟩⟩
  obtain ⟨hy', hyx⟩ := mem_filter.mp hy
  refine ⟨y, mem_filter.mpr ⟨hy', ?_⟩, hyx⟩
  intro z hz hzy
  exact eq_of_subset_of_card_le hzy (hmin _ (mem_filter.mpr ⟨hz, Subset.trans hzy hyx⟩))

theorem node_exists (c : Family ι) (hfull : univ ∈ c) (hempty : ∅ ∉ c)
    (hu : ∀ x ∈ c, ∀ y, x ⊆ y → y ∈ c) : ∃ a : Node ι, covered a = c := by
  obtain ⟨x, hx, _⟩ := below_first hfull
  have ne : ∀ i ∈ firstSets c, i.Nonempty := by
    intro i hi
    have hc := (mem_filter.mp hi).1
    exact nonempty_iff_ne_empty.mpr fun h => hempty (h ▸ hc)
  have mn : minimal (firstSets c) :=
    fun i hi _ hj h => (mem_filter.mp hj).2 i (mem_filter.mp hi).1 h
  let a : Node ι := ⟨firstSets c, ⟨x, hx⟩, ne, mn⟩
  refine ⟨a, ?_⟩
  ext s
  rw [mem_covered]
  constructor
  · rintro ⟨i, hi, his⟩
    exact hu i (mem_filter.mp (show i ∈ firstSets c from hi)).1 s his
  · exact below_first

def eventSum (p : Finset ι → ℝ) (a : Node ι) : ℝ := ∑ x ∈ covered a, p x

def exclusions (p : Finset ι → ℝ) (a : Node ι) : ℝ := -Real.log (eventSum p a)

theorem covered_add (a : Node ι) {d : Family ι} (hd : d ⊆ gaps a) :
    ∀ x ∈ covered a ∪ d, ∀ y, x ⊆ y → y ∈ covered a ∪ d := by
  intro x hx y hxy
  rcases mem_union.mp hx with h | h
  · exact mem_union_left _ (covers_more h hxy)
  · by_cases hy : y ∈ covered a
    · exact mem_union_left _ hy
    · rw [(mem_gaps.mp (hd h)).2 _ hxy hy]
      exact mem_union_right _ h

theorem extended_sum (p : Finset ι → ℝ) (hp : ∑ x, p x = 1)
    (a : Node ι) {d : Family ι} (hd : d ⊆ gaps a) :
    -Real.log (eventSum p a + ∑ x ∈ d, p x) =
    ∑ b ∈ lower a, if d ⊆ covered b then atoms (exclusions p) b else 0 := by
  let c := covered a ∪ d
  have he : eventSum p a + ∑ x ∈ d, p x = ∑ x ∈ c, p x :=
    (sum_union ((no_common_gap a).mono_right hd)).symm
  rw [he]
  by_cases hx : ∅ ∈ c
  · have hc : c = univ := eq_univ_of_forall (fun y =>
      covered_add a hd _ hx y (empty_subset _))
    have hz : ∅ ∈ d := (mem_union.mp hx).resolve_left (empty_uncovered _)
    rw [hc, hp, Real.log_one, neg_zero]
    symm
    refine sum_eq_zero fun b _ => ite_eq_right (fun h => empty_uncovered b (h hz))
  obtain ⟨z, hz⟩ := node_exists c (mem_union_left _ (full_covered a)) hx (covered_add a hd)
  have heq : (lower a).filter (fun b => d ⊆ covered b) = lower z := by
    ext b
    rw [mem_filter, mem_lower, mem_lower, covered_order, covered_order, hz]
    exact union_subset_iff.symm
  rw [← sum_filter, heq, reconstruct]
  unfold exclusions eventSum
  rw [hz]

theorem coefficient (a b : Node ι) (hb : b ∈ lower a) :
    (∑ d ∈ (gaps a).powerset, if d ⊆ covered b then (-1 : ℝ)^d.card else 0)
     = if b = a then 1 else 0 := by
  have h : ((gaps a).powerset.filter (fun d => d ⊆ covered b)) =
      (gaps a ∩ covered b).powerset := by
    ext d
    rw [mem_filter, mem_powerset, mem_powerset, subset_inter_iff]
  rw [← sum_filter, h]
  by_cases hba : b = a
  · subst b
    have hg : gaps a ∩ covered a = ∅ := disjoint_iff_inter_eq_empty.mp (no_common_gap a).symm
    simp [hg]
  · rw [ite_eq_right hba]
    have hs := sum_powerset_neg_one_pow_card_of_nonempty
      (strict_cross (mem_lower.mp hb) hba)
    exact_mod_cast hs

/-- Inversion uses only the event mass and the masses at the maximal
    uncovered patterns. This identity includes the bottom node. -/
theorem localized (p : Finset ι → ℝ) (hp : ∑ x, p x = 1) (a : Node ι) :
    atoms (exclusions p) a =
    ∑ d ∈ (gaps a).powerset, (-1 : ℝ)^d.card *
      -Real.log (eventSum p a + ∑ x ∈ d, p x) := by
  symm
  calc
    _ = ∑ d ∈ (gaps a).powerset, ∑ b ∈ lower a,
          (if d ⊆ covered b then (-1 : ℝ)^d.card else 0) * atoms (exclusions p) b := by
        refine sum_congr rfl fun d hd => ?_
        rw [extended_sum p hp a (mem_powerset.mp hd), mul_sum]
        refine sum_congr rfl fun b _ => ?_
        by_cases h : d ⊆ covered b <;> simp [h]
    _ = ∑ b ∈ lower a, if b = a then atoms (exclusions p) b else 0 := by
        rw [sum_comm]
        refine sum_congr rfl fun b hb => ?_
        rw [← sum_mul, coefficient a b hb]
        by_cases h : b = a <;> simp [h]
    _ = _ := by simp [mem_lower]

end PidOrder
